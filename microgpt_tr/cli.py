import argparse
import json
import logging
import math
import random
from pathlib import Path

from .data import Tokenizer, load_names, split_names
from .eval import eval_loss
from .mlp import softmax
from .model import gpt, new_cache
from .train import train
from .value import Value


def save_model(model, path):
    weights = {}
    for name, matrix in model["params"].items():
        weights[name] = [
            [weight.data for weight in row]
            for row in matrix
        ]

    saved_config = model["config"].copy()
    del saved_config["tokenizer"]

    model_data = {
        "config": saved_config,
        "chars": model["tokenizer"].chars,
        "weights": weights,
    }

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(model_data, ensure_ascii=False),
        encoding="utf-8",
    )


def load_model(path):
    model_data = json.loads(Path(path).read_text(encoding="utf-8"))
    tokenizer = Tokenizer(model_data["chars"])

    config = model_data["config"]
    config["tokenizer"] = tokenizer

    params = {}
    for name, matrix in model_data["weights"].items():
        params[name] = [
            [Value(weight) for weight in row]
            for row in matrix
        ]

    return {
        "tokenizer": tokenizer,
        "model_type": config["model_type"],
        "config": config,
        "params": params,
    }


def generate_name(model, rng, temperature):
    tokenizer = model["tokenizer"]
    config = model["config"]
    params = model["params"]
    cache = new_cache(config)

    token = tokenizer.BOS
    generated_tokens = []

    for position in range(config["block_size"]):
        logits = gpt(token, position, params, config, cache)

        # İlk seçimde BOS'u çıkararak boş isim üretilmesini önle.
        if position == 0:
            logits = logits[:tokenizer.BOS]

        max_logit = max(logit.data for logit in logits)
        scaled_logits = [
            Value((logit.data - max_logit) / temperature)
            for logit in logits
        ]
        probabilities = softmax(scaled_logits)
        weights = [probability.data for probability in probabilities]
        token = rng.choices(range(len(weights)), weights=weights, k=1)[0]

        if token == tokenizer.BOS:
            break

        generated_tokens.append(token)

    return tokenizer.decode(generated_tokens)


def main():
    parser = argparse.ArgumentParser(
        prog="python -m microgpt_tr",
        description="Türkçe isim modeli için komut satırı arayüzü.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    train_parser = subcommands.add_parser("train", help="Modeli eğit.")
    train_parser.add_argument("--data", default="data/raw_names.txt")
    train_parser.add_argument("--steps", type=int, default=1000)
    train_parser.add_argument("--optimizer", choices=["sgd", "adam"], default="adam")
    train_parser.add_argument("--seed", type=int, default=42)
    train_parser.add_argument("--out", type=Path, default=Path("models/model.json"))
    train_parser.add_argument(
        "--n-layer", type=int, default=1, help="Transformer katman sayısı."
    )
    train_parser.add_argument(
        "--learning-rate", type=float, help="Başlangıç öğrenme oranı."
    )
    train_parser.add_argument(
        "--split-seed",
        type=int,
        help="Veri bölme seed'i. Verilmezse --seed değeri kullanılır.",
    )

    generate_parser = subcommands.add_parser("generate", help="İsim üret.")
    generate_parser.add_argument("--weights", type=Path, required=True)
    generate_parser.add_argument("--n", type=int, default=20)
    generate_parser.add_argument("--temperature", type=float, default=1.0)
    generate_parser.add_argument("--seed", type=int, default=42)

    eval_parser = subcommands.add_parser("eval", help="Modelin loss değerini ölç.")
    eval_parser.add_argument("--weights", type=Path, required=True)
    eval_parser.add_argument("--data", default="data/raw_names.txt")
    eval_parser.add_argument("--split", choices=["val", "test"], default="val")

    args = parser.parse_args()

    if args.command == "train":
        if args.n_layer < 1:
            train_parser.error("--n-layer en az 1 olmalı.")

        learning_rate = args.learning_rate
        if learning_rate is None:
            learning_rate = 0.01 if args.optimizer == "adam" else 0.1

        if not math.isfinite(learning_rate) or learning_rate <= 0:
            train_parser.error("--learning-rate pozitif ve sonlu olmalı.")

        split_seed = args.seed if args.split_seed is None else args.split_seed

        logging.basicConfig(
            filename="train.log",
            encoding="utf-8",
            level=logging.INFO,
            format="%(asctime)s %(levelname)s %(message)s",
        )
        logging.info(
            "Eğitim başladı. Adım=%d, optimizer=%s, seed=%d, katman=%d, "
            "öğrenme oranı=%g, veri bölme seed'i=%d",
            args.steps,
            args.optimizer,
            args.seed,
            args.n_layer,
            learning_rate,
            split_seed,
        )

        names = load_names(args.data)
        train_names, _, _ = split_names(names, seed=split_seed)

        tokenizer = Tokenizer(names)
        config = {
            "tokenizer": tokenizer,
            "model_type": "transformer",
            "name": "cli_train",
            "n_embd": 16,
            "n_head": 4,
            "n_layer": args.n_layer,
            "block_size": 16,
            "learning_rate": learning_rate,
            "split_seed": split_seed,
        }

        model = train(config, train_names, args.steps, args.optimizer, args.seed)
        save_model(model, args.out)
        logging.info("Eğitim tamamlandı. Model kaydedildi: %s", args.out)

    elif args.command == "generate":
        if args.n < 1:
            generate_parser.error("--n en az 1 olmalı.")

        if not math.isfinite(args.temperature) or args.temperature <= 0:
            generate_parser.error("--temperature pozitif ve sonlu olmalı.")

        model = load_model(args.weights)
        rng = random.Random(args.seed)

        for _ in range(args.n):
            print(generate_name(model, rng, args.temperature))

    elif args.command == "eval":
        model = load_model(args.weights)
        names = load_names(args.data)
        split_seed = model["config"].get("split_seed", 42)
        _, val_names, test_names = split_names(names, seed=split_seed)

        selected_names = val_names if args.split == "val" else test_names
        loss = eval_loss(model, selected_names)

        print(f"{args.split} loss ({len(selected_names)} isim): {loss:.6f}")