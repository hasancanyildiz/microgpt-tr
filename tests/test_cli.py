from microgpt_tr.cli import load_model, save_model
from microgpt_tr.data import Tokenizer
from microgpt_tr.eval import eval_loss
from microgpt_tr.train import train


# JSON'a kaydedilip yüklenen modelin aynı isimlerde aynı loss'u verdiğini doğrular.
def test_save_and_load_preserve_loss(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    train_names = ["ali", "ayşe"]
    eval_names = ["şila", "asya"]
    tokenizer = Tokenizer(train_names + eval_names)
    config = {
        "tokenizer": tokenizer,
        "model_type": "transformer",
        "name": "save_load_test",
        "n_embd": 4,
        "n_head": 1,
        "n_layer": 1,
        "block_size": 8,
        "learning_rate": 0.01,
    }

    model = train(config, train_names, steps=1, optimizer="adam", seed=42)
    loss_before = eval_loss(model, eval_names)

    model_path = tmp_path / "models" / "test_model.json"
    save_model(model, model_path)
    loaded_model = load_model(model_path)
    loss_after = eval_loss(loaded_model, eval_names)

    assert loss_before == loss_after