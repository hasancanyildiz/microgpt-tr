from microgpt_tr.data import split_names ,load_names,Tokenizer
# split_names() fonksiyonunun veri kümelerini doğru boyutlarda oluşturduğunu test ediyoruz.

def test_split_sizes():
    names = [f"isim-{index}" for index in range(250)]

    train_names, val_names, test_names = split_names(names, seed=42)

    assert len(train_names) == 60
    assert len(val_names) == 100
    assert len(test_names) == 90

#Bu testin amacı bir ismin train, validation ve test kümelerinden yalnızca
#  birinde yer aldığını kontrol etmek.
def test_splits_do_not_overlap():
    names = [f"isim-{index}" for index in range(250)]

    train_names, val_names, test_names = split_names(names, seed=42)

    train_set = set(train_names)
    val_set = set(val_names)
    test_set = set(test_names)

    assert train_set.isdisjoint(val_set)
    assert train_set.isdisjoint(test_set)
    assert val_set.isdisjoint(test_set)

#load_names() tekrar eden isimleri silerken ilk görülme
# sırasını koruyor mu diye test ediyoruz.

def test_dedup_keeps_order(tmp_path):
    names_file = tmp_path / "names.txt"
    names_file.write_text("veli\nali\nveli\nayşe\nali\n", encoding="utf-8")

    names = load_names(names_file)

    assert names == ["veli", "ali", "ayşe"]

#Bu test, bir ismi encode() ile sayılara çevirip decode() ile geri aldığımızda aynı
# ismi elde ettiğimizi kontrol ediyor.
def test_turkish_tokenizer_round_trip():
    names = ["ismet", "ışık", "çağrı"]
    tokenizer = Tokenizer(names)

    for name in names:
        tokens = tokenizer.encode(name)
        assert tokenizer.decode(tokens) == name