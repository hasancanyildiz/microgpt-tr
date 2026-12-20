# microgpt-tr
[![CI](https://github.com/hasancanyildiz/microgpt-tr/actions/workflows/ci.yml/badge.svg?branch=ay4-paketleme)](https://github.com/hasancanyildiz/microgpt-tr/actions/workflows/ci.yml?query=branch%3Aay4-paketleme)

Karpathy'nin microGPT'sini adım adım öğrenip Türkçe isimlerle eğitiyorum.
Kaynak: microgpt.jtauber.com
Veri: Sevan Nişanyan, Nişanyan Adlar (nisanyanadlar.com)

## Hafta 1 Model Karşılaştırması

Loss, tahmin edilen token başına ortalama olarak hesaplandı. Sinir ağı modelleri seed 42 ile 1000 adım eğitildi. Counting modeli ise eğitim kümesindeki karakter geçişlerini saydı.

| Model | Parametre | Optimizer | Train loss (ilk 100 isim) | Val loss |
| --- | --- | --- | ---: | ---: |
| Counting                 | 900 sayım hücresi | — | 2.4290 | 2.4638 |
| MLP                      | 3424 | SGD | 2.4881 | 2.4985 |
| Attention (1 başlık)     | 4288 | SGD | 2.3187 | 2.3009 |
| Transformer (4 başlık)   | 4288 | SGD | 2.3198 | 2.3021 |
| Transformer (4 başlık)   | 4288 | Adam | 2.2563 | **2.2476** |
| Rastgele tahmin (ln(30)) | 0 | — | 3.4012 | 3.4012 |

Counting satırındaki 900, 30 × 30 geçiş tablosunun hücre sayısıdır. Rastgele tahmin satırı, 30 token’ın her birine eşit olasılık veren teorik referanstır.

Beş modelin train ve val loss değerlerini yeniden hesaplayıp tabloyu terminalde görmek için proje klasöründe, sanal ortam açıkken şu komutu çalıştır:

```bash
python -m microgpt_tr.eval
```

Komut sinir ağı modellerini yeniden eğittiği için tablonun tamamlanması birkaç dakika sürebilir.

## Sonuçların Yorumu

En düşük val loss, 2.2476 ile dört başlıklı Transformer’ın Adam koşusunda çıktı. Bu değer, ikinci sıradaki tek başlıklı Attention modelinden yaklaşık 0.0534 daha düşük. Adam’ın birinci olacağına dair tahminim tuttu, ancak tek başlıklı Attention dört başlıklı SGD koşusunu yaklaşık 0.0012 farkla geçti. Ayrıca Counting modeli, MLP’den daha düşük val loss verdi. Beş model de eşit olasılıklı tahmin referansı olan 3.4012’nin altında kaldı. Dört başlıklı Transformer’ın Adam ve SGD koşularında öğrenme oranları da farklı olduğu için aradaki farkı yalnızca optimizer’a bağlayamam.


## Modeli terminalden kullanma

Aşağıdaki komutları proje klasöründe, sanal ortam açıkken çalıştır.

### 1. Modeli eğit

Modeli Adam ile 1000 adım eğit. Komut tamamlandığında model `models/adam.json` dosyasına kaydedilir. Eğitim ilerlemesini `train.log` dosyasından takip edebilirsin.

```bash
python -m microgpt_tr train --steps 1000 --optimizer adam --seed 42 --out models/adam.json
```

### 2. İsim üret

Bir önceki adımda kaydettiğin modeli yükle ve 20 isim üret.

```bash
python -m microgpt_tr generate --weights models/adam.json --n 20 --temperature 0.5 --seed 1
```

### 3. Modeli değerlendir

Aynı modeli 100 doğrulama ismi üzerinde değerlendir. Komut, tahmin edilen token başına ortalama kaybı (`val loss`) gösterir. Bu eğitimde sonuç `2.247558` oldu.

```bash
python -m microgpt_tr eval --weights models/adam.json --split val
```

### 4. API'yi çalıştır

Önce eğitim adımını çalıştırıp `models/adam.json` dosyasını oluştur.
Sunucu açılırken bu dosyayı bir kez yükler.

```bash
python -m uvicorn microgpt_tr.api:app --reload
```

Sunucu açıkken ikinci bir terminalden istek gönder:

```bash
curl http://127.0.0.1:8000/health
curl 'http://127.0.0.1:8000/generate?n=10&temperature=0.5&seed=42'
```

`/health` servisin durumunu, `/generate` ise JSON olarak bir isim listesi
döndürür. `n` 1–50, `temperature` 0.1–2.0 aralığında olmalıdır.
API'yi tarayıcıda denemek için [dokümantasyon ekranını](http://127.0.0.1:8000/docs) aç.



## Üretilen İsimlerin Yenilik Ölçümü

Adam modelinden `seed=42` ile her sıcaklıkta 100 isim ürettim.
Karşılaştırma için kullandığım 896 eğitim isminin ortalama uzunluğu
5,69 karakterdi.

| Sıcaklık | Üretilen isim | Eğitim listesinde bulunan çıktı | Grup içi tekrar | Ortalama uzunluk |
| ---: | ---: | ---: | ---: | ---: |
| 0.5 | 100 | 6/100 | 3/100 | 4,63 karakter |
| 1.0 | 100 | 0/100 | 0/100 | 5,17 karakter |

Eğitim listesiyle eşleşmeleri her çıktı için ayrı saydım. Bir isim
aynı grupta birden fazla üretildiyse ilkinden sonraki kopyaları
tekrar olarak saydım.

Bu örneklemde 1.0 sıcaklığı daha çeşitli ve ortalama olarak daha uzun
isimler üretti. İki grubun ortalama uzunluğu da eğitim kümesinin
ortalamasından düşüktü. Bu gözlem, her sıcaklık için 100 çıktı ve
seed 42 ile sınırlıdır.


## Kurulum

Python 3.10 veya üzeri gerekir. GitHub Actions testleri Python 3.11 ile çalıştırır.

```bash
git clone -b ay4-paketleme https://github.com/hasancanyildiz/microgpt-tr.git
cd microgpt-tr
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```


## Deney Özeti

Ortak referansın doğrulama loss'u 2.247558 idi. Tek katmanlı modeli
5000 adım eğitmek bu değeri 2.139195'e düşürdü. 1000 adımda ikinci
katmanı eklemek loss'u 2.257864'e çıkardı. Başlangıç öğrenme oranını
0.01'den 0.003'e düşürmek de iki farklı seed'de daha yüksek
doğrulama loss'u verdi. Ayarlar ve tekrar üretme komutları
[deney notlarında](experiments.md) yer alıyor.

## Proje Yapısı

| Konum | İçerik |
| --- | --- |
| `microgpt_tr/` | Veri hazırlama, otomatik türev, modeller, eğitim, CLI ve API |
| `data/` | Türkçe isim verisi |
| `tests/` | Model, CLI ve API dâhil otomatik testler |
| `notebooks/` | Ay 3'teki model çalışmaları |
| `notes/`, `reports/` | Haftalık çalışma notları ve raporlar |
| `experiments.md`, `profile.md` | Deney sonuçları ve hız ölçümleri |
| `.github/workflows/ci.yml` | GitHub Actions test akışı |

## Sınırlamalar

- Örnek Adam modeli 4.288 parametreye sahip ve 896 isimle eğitildi.
- Her eğitim adımında bir isim işleniyor. Model, isimleri karakter
  karakter üretiyor ve en fazla 16 karakter oluşturabiliyor.
- Çıktılar eğitim verisindeki bir isimle eşleşebilir, tekrar edebilir
  veya gerçek bir isme benzemeyebilir.
- Yenilik ölçümü sıcaklık başına 100 örneğe ve tek üretim seed'ine dayanıyor.