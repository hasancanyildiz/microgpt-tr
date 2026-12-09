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