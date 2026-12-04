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


## Cuma: Komut satırı arayüzü

- `train`, `generate` ve `eval` alt komutları eklendi ve terminalden denendi.
- Model ayarları ve ağırlıkları JSON'a kaydedildi. Kaydetme ve yükleme testinde aynı isimler için loss değeri değişmedi.
- `generate` komutu 20 örnek üretti. `eval` komutu, tek adım eğitilen model için 100 doğrulama isminde 3.382220 loss hesapladı.
- Eğitim başlangıcı, adım loss'u ve modelin kaydedildiği yol `train.log` dosyasına INFO seviyesinde yazıldı.
- Doğrulama: `python -m pytest -q` sonucu `20 passed`.


## Cumartesi: tmux ile eğitim

- Adam ile 1000 adımlık eğitim tmux içinde 47,149 saniyede tamamlandı. İlerlemeyi `train.log` üzerinden takip ettim ve modeli `models/adam.json` dosyasına kaydettim.
- Model 20 isim üretti. Örnekler: ayray, mela, sera, enis.
- 100 doğrulama isminde token başına ortalama loss 2.247558 çıktı.