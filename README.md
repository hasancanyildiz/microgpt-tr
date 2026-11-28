# microgpt-tr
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

## Sonuçların Yorumu

En düşük val loss, 2.2476 ile dört başlıklı Transformer’ın Adam koşusunda çıktı. Bu değer, ikinci sıradaki tek başlıklı Attention modelinden yaklaşık 0.0534 daha düşük. Adam’ın birinci olacağına dair tahminim tuttu, ancak tek başlıklı Attention dört başlıklı SGD koşusunu yaklaşık 0.0012 farkla geçti. Ayrıca Counting modeli, MLP’den daha düşük val loss verdi. Beş model de eşit olasılıklı tahmin referansı olan 3.4012’nin altında kaldı. Dört başlıklı Transformer’ın Adam ve SGD koşularında öğrenme oranları da farklı olduğu için aradaki farkı yalnızca optimizer’a bağlayamam.