"""Modellerin isim verisindeki tahmin başarısını ölçer.
Bir model ve isim listesi alır; tahmin edilen token başına ortalama loss döndürür.
"""

import math

from .bigram import BigramModel
from .mlp import linear, softmax
from .model import gpt, new_cache


def eval_loss(model, names):
    """İsim listesindeki token başına ortalama loss değerini hesaplar."""
    if not names:
        raise ValueError("names boş olamaz.")

    total_loss = 0.0
    total_tokens = 0

    if isinstance(model, BigramModel):
        tokenizer = model.tokenizer

        for name in names:
            tokens = tokenizer.encode(name)

            for current, target in zip(tokens, tokens[1:]):
                probability = model.probabilities(current)[target]
                total_loss -= math.log(probability)
                total_tokens += 1

        return total_loss / total_tokens

    tokenizer = model["tokenizer"]
    model_type = model["model_type"]
    config = model["config"]
    params = model["params"]

    for name in names:
        tokens = tokenizer.encode(name)
        token_count = min(config["block_size"], len(tokens) - 1)

        if model_type == "transformer":
            cache = new_cache(config)

        for position in range(token_count):
            if model_type == "mlp":
                x = params["wte"][tokens[position]]
                x = linear(x, params["mlp_fc1"])
                x = [value.relu() for value in x]
                logits = linear(x, params["mlp_fc2"])
            elif model_type == "transformer":
                logits = gpt(
                    tokens[position],
                    position,
                    params,
                    config,
                    cache,
                )
            else:
                raise ValueError(
                    "model_type 'mlp' veya 'transformer' olmalı."
                )

            probabilities = softmax(logits)
            target = tokens[position + 1]
            total_loss -= math.log(probabilities[target].data)
            total_tokens += 1

    if total_tokens == 0:
        raise ValueError("Değerlendirilecek token bulunamadı.")

    return total_loss / total_tokens




def main():
    from pathlib import Path

    from .data import Tokenizer, load_names, split_names
    from .train import train

    seed = 42
    data_path = Path(__file__).resolve().parents[1] / "data" / "raw_names.txt"
    names = load_names(data_path)
    train_names, val_names, _ = split_names(names, seed=seed)
    tokenizer = Tokenizer(names)

    print("| Model | Parametre | Optimizer | Train loss (ilk 100 isim) | Val loss |", flush=True)
    print("| --- | ---: | --- | ---: | ---: |", flush=True)

    def print_row(label, model, parameter_count, optimizer):
        train_loss = eval_loss(model, train_names[:100])
        val_loss = eval_loss(model, val_names)
        print(
            f"| {label} | {parameter_count} | {optimizer} "
            f"| {train_loss:.4f} | {val_loss:.4f} |",
            flush=True,
        )

    counting = BigramModel(tokenizer).fit(train_names)
    print_row(
        "Counting", counting, f"{tokenizer.vocab_size ** 2} sayım hücresi", "—"
    )

    runs = [
        ("MLP", "h1_mlp", "mlp", 1, "sgd", 1.0),
        ("Attention (1 başlık)", "h1_attention1", "transformer", 1, "sgd", 0.1),
        ("Transformer (4 başlık)", "h1_transformer4_sgd", "transformer", 4, "sgd", 0.1),
        ("Transformer (4 başlık)", "h1_transformer4_adam", "transformer", 4, "adam", 0.01),
    ]

    for label, run_name, model_type, n_head, optimizer, learning_rate in runs:
        config = {
            "tokenizer": tokenizer,
            "model_type": model_type,
            "name": run_name,
            "n_embd": 16,
            "n_head": n_head,
            "n_layer": 1,
            "block_size": 16,
            "learning_rate": learning_rate,
        }
        model = train(config, train_names, steps=1000, optimizer=optimizer, seed=seed)
        parameter_count = sum(
            len(row) for matrix in model["params"].values() for row in matrix
        )
        print_row(label, model, parameter_count, optimizer.upper())


if __name__ == "__main__":
    main()