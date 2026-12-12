# Hafta 3 Deneyleri

## Deney 1 — Eğitim adımı: 1000 → 5000

- Değişen tek ayar: Eğitim adımı sayısı 1000'den 5000'e çıkacak.
- Sabit ayarlar: Adam, 4 başlık, 1 katman, embedding boyutu 16,
  başlangıç öğrenme oranı 0.01, aynı veri bölmesi ve seed 42.
- Hipotezim: 5000 adımda doğrulama loss'unun düşmesini bekliyorum.
  Eğitim loss'u doğrulama loss'undan daha fazla düşerse aradaki
  farkın büyümesini bekliyorum.
- Ölçüm: İki modelin de aynı ilk 100 eğitim isminde ve aynı 100
  doğrulama isminde token başına ortalama loss'unu karşılaştıracağım.


### Deney 1 Sonuçları

| Eğitim adımı | Train loss (ilk 100 isim) | Val loss (100 isim) | Parametre | Süre |
|---:|---:|---:|---:|---:|
| 1000 | 2.256270 | 2.247558 | 4288 | 44,905 sn |
| 5000 | 1.984639 | 2.139195 | 4288 | 4 dk 26,892 sn |

5000 adımda train loss 0.271631, val loss 0.108363 düştü.
Train ve val loss arasındaki mutlak fark 0.008712'den 0.154556'ya çıktı.
Hipotezimin iki kısmı da tuttu. Ancak val loss da düştüğü için farkın
büyümesi tek başına aşırı uyum olduğunu göstermiyor. 5000 adımlık
koşu yaklaşık 5,9 kat daha uzun sürdü.

Not: Öğrenme oranı toplam adım sayısına göre azaldığı için iki koşuda
başlangıç oranı aynı olsa da adım başına öğrenme oranı farklı ilerledi.



## Deney 2 — Katman sayısı: 1 → 2

- Değişen tek model ayarı: `n_layer` 1'den 2'ye çıkacak.
- Sabit ayarlar: 1000 adım, Adam, 4 başlık, embedding boyutu 16,
  başlangıç öğrenme oranı 0.01, aynı veri bölmesi ve seed 42.
- Parametre tahminim: İkinci katman 3072 ağırlık ekler.
  İki katmanlı modelde 4288 + 3072 = 7360 parametre bekliyorum.
- Hipotezim: Ek katmanın karakter ilişkilerini öğrenmeye yardımcı
  olacağını ve doğrulama loss'unu düşüreceğini tahmin ediyorum.
  Eğitim süresinin de uzamasını bekliyorum.




### Deney 2 Sonuçları

| Katman | Train loss (ilk 100 isim) | Val loss (100 isim) | Parametre | Süre |
|---:|---:|---:|---:|---:|
| 1 | 2.256270 | 2.247558 | 4288 | 44,905 sn |
| 2 | 2.261145 | 2.257864 | 7360 | 105,316 sn |

İki modeli de 1000 adım, Adam ve seed 42 ile eğittim.
İki katmanlı modelin parametre sayısı elle hesapladığım 7360 ile eşleşti.
İkinci katman eklendiğinde train loss 0.004875, val loss 0.010306 arttı.
Eğitim 60,411 saniye uzadı. Val loss'un düşeceği tahminim bu koşuda
tutmadı. Fark küçük olduğu için tek seed ile iki katmanın genel olarak
daha kötü olduğu sonucuna varamam.



## Deney 3 — Başlangıç öğrenme oranı: 0.01 → 0.003

- Bu ayarı seçtim çünkü modelin boyutunu değiştirmeden daha küçük
  ağırlık güncellemelerinin sonucunu görmek istiyorum.
- Sabit ayarlar: 1000 adım, Adam, 4 başlık, 1 katman, embedding
  boyutu 16, aynı veri bölmesi ve seed 42.
- Hipotezim: Daha düşük öğrenme oranıyla modelin 1000 adımda daha
  yavaş öğrenmesini ve val loss'un 2.247558'den yüksek çıkmasını bekliyorum.
- İki modeli aynı ilk 100 eğitim ismi ve aynı 100 doğrulama ismi
  üzerinde karşılaştıracağım.


### Deney 3 Sonuçları

| Model seed'i | Başlangıç öğrenme oranı | Train loss (ilk 100 isim) | Val loss (100 isim) | Parametre | Süre |
|---:|---:|---:|---:|---:|---:|
| 42 | 0.01 | 2.256270 | 2.247558 | 4288 | 44,905 sn |
| 42 | 0.003 | 2.299914 | 2.279578 | 4288 | 54,585 sn |
| 43 | 0.01 | 2.253326 | 2.244697 | 4288 | 48,538 sn |
| 43 | 0.003 | 2.299367 | 2.286622 | 4288 | 49,042 sn |

Dört koşuda da 1000 adım, Adam, tek katman ve aynı veri bölmesini
(split seed 42) kullandım. Öğrenme oranını 0.003'e düşürdüğümde
val loss seed 42'de 0.032020, seed 43'te 0.041925 arttı.
Öğrenme oranı sabitken seed değişiminin yarattığı val loss farkı
0.01 için 0.002861, 0.003 için 0.007044 oldu. Bu iki seed'de öğrenme
oranının etkisi daha büyüktü ve hipotezim desteklendi. Sonucum bu
model ve 1000 adımlık eğitim ayarlarıyla sınırlı.