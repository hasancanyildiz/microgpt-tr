## Pazartesi-Salı: Veri ve Value testleri

- `test_data.py` içinde veri kümelerinin boyutları ve birbirinden ayrılığı, tekrarların ilk görülme sırasının korunması ve 
  Türkçe isimlerde tokenizer round-trip davranışı test edildi.
- `test_value.py` içinde toplama, çarpma, üs, log, exp ve ReLU gradyanları ayrı testlerle kontrol edildi.
- Bileşik bir ifadenin `backward()` gradyanı, merkezi fark yöntemiyle hesaplanan sayısal türevle karşılaştırıldı.
- Doğrulama: `python -m pytest tests/test_data.py tests/test_value.py -q` sonucu 12 test geçti.
