## Pazartesi-Salı: Veri ve Value testleri

- `test_data.py` içinde veri kümelerinin boyutları ve birbirinden ayrılığı, tekrarların ilk görülme sırasının korunması ve 
  Türkçe isimlerde tokenizer round-trip davranışı test edildi.
- `test_value.py` içinde toplama, çarpma, üs, log, exp ve ReLU gradyanları ayrı testlerle kontrol edildi.
- Bileşik bir ifadenin `backward()` gradyanı, merkezi fark yöntemiyle hesaplanan sayısal türevle karşılaştırıldı.
- Doğrulama: `python -m pytest tests/test_data.py tests/test_value.py -q` sonucu 12 test geçti.

## Çarşamba-Perşembe: Model testleri

- Modelin 4.288 parametresi olduğu ve softmax olasılıklarının toplamının 1 olduğu doğrulandı.
- KV cache’in her token ile büyüdüğü ve yeni oluşturulan cache’in boş başladığı kontrol edildi.
- Aynı seed ile yapılan iki eğitimde ilk adım loss değeri aynı çıktı.
- Büyük logit testinde maksimum değeri çıkarma işlemi kaldırılınca `OverflowError` oluştu: 1 başarısız, 18 başarılı.
- İşlem geri eklendikten sonra `python -m pytest -q` sonucu: 19 başarılı test.