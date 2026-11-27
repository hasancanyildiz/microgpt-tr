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
