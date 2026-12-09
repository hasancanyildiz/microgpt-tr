from microgpt_tr.model import init_params,gpt, new_cache
import pytest

from microgpt_tr.mlp import softmax
from microgpt_tr.value import Value 

import csv

from microgpt_tr.data import Tokenizer
from microgpt_tr.train import train
import math

#Bu test, modelin ağırlıklarını tek tek sayıp 
# toplam parametre sayısının 4.288 olduğunu doğrular.
def test_model_parameter_count():
    config = {
        "n_embd": 16,
        "n_head": 4,
        "n_layer": 1,
        "block_size": 16,
    }
    params = init_params(config, seed=42, vocab_size=30)

    parameter_count = 0

    for matrix in params.values():
        for row in matrix:
            parameter_count += len(row)

    assert parameter_count == 4288


#Bu test fonksiyonu, softmax’ın üç örnek skordan ürettiği 
# olasılıkların toplamının yaklaşık 1 olduğunu doğruluyor.
def test_softmax_sums_to_one():
    logits = [Value(1.0), Value(2.0), Value(3.0)]
    probabilities = softmax(logits)

    total = 0.0
    for probability in probabilities:
        total += probability.data

    assert total == pytest.approx(1.0)


#Bu test, modelin işlediği her token için KV cache’e bir key 
# ve bir value eklediğini doğrular.
def test_kv_cache_grows_with_each_token():
    config = {
        "n_embd": 16,
        "n_head": 4,
        "n_layer": 1,
        "block_size": 16,
    }
    params = init_params(config, seed=42, vocab_size=30)
    cache = new_cache(config)

    gpt(29, 0, params, config, cache)  # BOS token'ı, konum 0
    assert len(cache["keys"][0]) == 1
    assert len(cache["values"][0]) == 1

    gpt(0, 1, params, config, cache)  # Örnek token, konum 1
    assert len(cache["keys"][0]) == 2
    assert len(cache["values"][0]) == 2

#Bu test, ilk isim KV cache’i doldurduktan sonra ikinci ismin boş bir 
# KV cache ile başladığını doğrular.
def test_new_name_starts_with_empty_cache():
    config = {
        "n_embd": 16,
        "n_head": 4,
        "n_layer": 1,
        "block_size": 16,
    }
    params = init_params(config, seed=42, vocab_size=30)

    first_cache = new_cache(config)
    gpt(29, 0, params, config, first_cache)

    second_cache = new_cache(config)

    assert first_cache["keys"][0]
    assert first_cache["values"][0]
    assert second_cache["keys"][0] == []
    assert second_cache["values"][0] == []


#Bu test, model aynı veri, ayarlar ve seed ile iki kez eğitildiğinde ilk 
# eğitim adımındaki loss değerinin aynı çıktığını doğrular.
def test_same_seed_produces_same_first_step_loss(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    names = ["ali", "ayşe"]
    config = {
        "tokenizer": Tokenizer(names),
        "model_type": "transformer",
        "name": "seed_check",
        "n_embd": 16,
        "n_head": 4,
        "n_layer": 1,
        "block_size": 16,
    }

    losses = []
    for _ in range(2):
        train(config, names, steps=1, optimizer="sgd", seed=42)

        csv_path = tmp_path / "runs" / "seed_check.csv"
        with csv_path.open(newline="", encoding="utf-8") as file:
            first_row = next(csv.DictReader(file))
            losses.append(float(first_row["loss"]))

    assert losses[0] == losses[1]


# Büyük skorlarla softmax'ın sonlu olasılıklar ürettiğini kontrol eder.
def test_softmax_is_stable_for_large_logits():
    logits = [Value(1000.0), Value(0.0), Value(-1000.0)]
    probabilities = softmax(logits)

    for probability in probabilities:
        assert math.isfinite(probability.data)

    assert probabilities[0].data == pytest.approx(1.0)


# İki katmanlı Transformer'ın parametre sayısını doğrular.
def test_two_layer_parameter_count():
    config = {
        "n_embd": 16,
        "n_head": 4,
        "n_layer": 2,
        "block_size": 16,
    }
    params = init_params(config, seed=42, vocab_size=30)

    parameter_count = 0
    for matrix in params.values():
        for row in matrix:
            parameter_count += len(row)

    assert parameter_count == 7360