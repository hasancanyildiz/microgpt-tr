import pytest
from fastapi.testclient import TestClient

from microgpt_tr import api
from microgpt_tr.cli import save_model
from microgpt_tr.data import Tokenizer
from microgpt_tr.model import init_params


@pytest.fixture
def client(tmp_path, monkeypatch):
    tokenizer = Tokenizer(["ali", "ayla"])
    config = {
        "tokenizer": tokenizer,
        "model_type": "transformer",
        "n_embd": 4,
        "n_head": 1,
        "n_layer": 1,
        "block_size": 8,
    }

    params = init_params(config, seed=42, vocab_size=tokenizer.vocab_size)
    weights_path = tmp_path / "test_model.json"
    save_model(
        {"config": config, "tokenizer": tokenizer, "params": params},
        weights_path,
    )
    monkeypatch.setattr(api, "MODEL_PATH", weights_path)

    with TestClient(api.app) as test_client:
        yield test_client


def test_health_returns_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_generate_returns_requested_number_of_names(client):
    response = client.get(
        "/generate",
        params={"n": 3, "temperature": 0.5, "seed": 42},
    )

    assert response.status_code == 200
    names = response.json()
    assert isinstance(names, list)
    assert len(names) == 3
    assert all(isinstance(name, str) and name for name in names)


def test_generate_rejects_invalid_parameters(client):
    for params, field in (
        ({"n": 500}, "n"),
        ({"temperature": 2.1}, "temperature"),
    ):
        response = client.get("/generate", params=params)

        assert response.status_code == 422
        assert response.json()["detail"][0]["loc"] == ["query", field]