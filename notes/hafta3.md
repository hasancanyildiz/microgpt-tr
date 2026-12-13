# Hafta 3 Notları

## Pazartesi–Salı: Profil çıkarma ve hız

- 100 adımlık eğitimi `cProfile` ile inceledim. `pstats` tablolarını ve yorumumu `profile.md` dosyasına ekledim.
- `build_topo` içinde daha önce ziyaret edilen düğümler için gereksiz çağrıları azalttım.
- Adam ve seed 42 ile ölçülen süre 4,844 saniyeden 4,498 saniyeye düştü.
- Doğrulama loss'u 2.634737 kaldı ve 100 adımın loss değerleri birebir eşleşti.
- `python -m pytest -q` sonucu: 20 test geçti.



## Çarşamba–Perşembe — İlk iki deney

- İki deneyde de hipotezimi sonuçları görmeden önce commit ettim.
- Deney 1'de aynı modeli 1000 yerine 5000 adım eğittim. Val loss
  2.247558'den 2.139195'e düştü. Train ve val loss arasındaki fark
  büyüdü, ancak doğrulama sonucu da iyileşti.
- Deney 2'de katman sayısını 1'den 2'ye çıkardım. Elle hesapladığım
  7360 parametreyi test doğruladı. Eğitim yaklaşık 2,35 kat uzun
  sürdü ve val loss 2.257864'e yükseldi. Bu aşamada 21 test geçti.

## Cuma — Öğrenme oranı ve seed kontrolü

- Modelin boyutunu ve eğitim adımını sabit tutarak başlangıç öğrenme
  oranını 0.01'den 0.003'e düşürdüm.
- Model seed'leri 42 ve 43 ile iki karşılaştırma yaptım. Eğitim ve
  doğrulama isimlerini aynı tutmak için veri bölme seed'ini 42'de tuttum.
- 0.003 ile val loss, seed 42'de 0.032020, seed 43'te 0.041925 arttı.
  Bu modelde 1000 adımlık koşulda 0.01 iki seed'de de daha iyi sonuç verdi.

## Cumartesi — Deney özeti ve okuma

- Üç deneyi ortak referansla karşılaştıran tabloyu ve yeniden üretme
  komutlarını `experiments.md` dosyasına ekledim.
- Altı kayıtlı modeli `eval` ile tekrar ölçtüm. Tüm val loss değerleri
  önceki sonuçlarla eşleşti.
- Sonraki deney fikrim, 0.003 öğrenme oranını 5000 adımda deneyip
  0.01 ile aynı adım sayısında karşılaştırmak.
- Teknik okuma konusu öğrenme oranıydı. LeetCode 303 ve 560 için
  birikimli toplam yaklaşımını ve Big-O analizini hazırladım.

## Bu hafta öğrendiklerim

- Hız değişikliğini değerlendirirken süreyi ölçmenin yanında aynı seed
  ile loss değerlerinin korunup korunmadığını da kontrol ettim.
- İkinci katmanın val loss'u düşüreceğini tahmin etmiştim. Aynı 1000
  adımda modelin büyümesi tek başına daha iyi sonuç getirmedi.
- Model seed'i ile veri bölme seed'ini ayrı tutunca başlangıç
  ağırlıklarının etkisini aynı doğrulama isimleri üzerinde inceleyebildim.