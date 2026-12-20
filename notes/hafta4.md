# Hafta 4 Notları

## Pazartesi–Salı — FastAPI servisi
- Hafta 4’ün ilk iki gününde, eğittiğim isim üretme modelini FastAPI ile HTTP üzerinden istek alıp JSON biçiminde isim listesi döndüren bir servise dönüştürdüm.
- `/health` uç noktası `{"status":"ok"}` döndürdü.
- Modeli sunucu açılırken bir kez yükledim. `/generate` her istekte
  bellekteki modeli kullanıp JSON biçiminde bir isim listesi döndürdü.
- `n` için 1–50, `temperature` için 0.1–2.0 aralıklarını doğruladım.

| curl isteği | Durum | Çıktı |
|---|---|---|
| `n=1&temperature=0.5&seed=42` | `200 OK` | `["mala"]` |
| `n=3&temperature=0.5&seed=42` | `200 OK` | `["mala","mokel","galin"]` |
| `n=5&temperature=1.0&seed=7` | `200 OK` | `["farat","ananel","taklüyi","ayfalt","cerhalan"]` |
| `n=500` | `422` | `n` en fazla 50 olabilir. |

- `TestClient` ile sağlık kontrolünü, isim listesini ve geçersiz
  parametrelerin reddedilmesini test ettim. 3 API testi ve toplam
  24 test geçti.
- PowerShell'de `curl` komutu `Invoke-WebRequest` açtı. İstekleri
  `curl.exe` ile gönderince beklediğim HTTP durum kodlarını gördüm.


## Çarşamba–Perşembe — GitHub Actions ve CI

- `.github/workflows/ci.yml` dosyasını ekledim. GitHub Actions,
  her push ve pull request'te projeyi Python 3.11 ile kurup
  `python -m pytest -q` çalıştırıyor.
- `ay4-paketleme` dalındaki ilk CI çalışması başarılı oldu.
- Deneme PR'ında `/health` testinin beklediği durum kodunu
  geçici olarak 200'den 201'e değiştirdim. API 200 döndürdüğü
  için `8c71289` commit'inde test başarısız oldu.
- `b5aa505` commit'iyle beklentiyi yeniden 200 yaptım.
  Aynı PR'da hem push hem pull request kontrolleri geçti.
- Kırmızı ve yeşil sonuçları rapor için kaydettim. README'ye
  `ay4-paketleme` dalının CI durumunu gösteren rozeti ekledim.

[İlk başarılı CI çalışması](https://github.com/hasancanyildiz/microgpt-tr/actions/runs/49815424808)
[Kırmızı ve yeşil sonuçların görüldüğü PR #1](https://github.com/hasancanyildiz/microgpt-tr/pull/1)

## Cuma — İsimlerin yenilik ölçümü ve README

- Adam modeliyle seed 42 kullanarak 200 isim ürettim. Sıcaklık
  0.5 ve 1.0 için 100'er çıktı aldım.
- Sıcaklık 0.5'te 6 çıktı eğitim listesinde vardı. Grup içinde
  3 tekrar saydım. Ortalama uzunluk 4,63 karakterdi.
- Sıcaklık 1.0'da eğitim listesiyle eşleşme ve grup içi tekrar
  görmedim. Ortalama uzunluk 5,17 karakterdi.
- 896 eğitim isminin ortalaması 5,69 karakterdi. Bu örneklemde
  sıcaklık 1.0 daha çeşitli ve ortalama uzunluğu eğitim isimlerine
  daha yakın çıktılar verdi.
- Ölçüm tablosunu README'ye ekledim. Kurulum, eğitim, isim üretme,
  değerlendirme ve API kullanımı bölümlerini tamamladım. Val
  tablosunu, deney özetini, proje yapısını ve sınırlamaları ekledim.

  ### Docker denemesi

- `docker build -t microgpt-tr .` komutuyla API imajını oluşturdum.
- Eğitilmiş `models/adam.json` dosyasını konteynere salt okunur olarak
  bağladım. Bilgisayarımdaki 8000 portu dolu olduğu için konteynerin
  8000 portunu bilgisayarımdaki 8001 portuna bağladım.
- `curl.exe` ile iki uç noktanın da `200 OK` döndürdüğünü doğruladım.
  `/health` yanıtı `{"status":"ok"}`, `/generate` yanıtı
  `["mala","mokel","galin"]` oldu.




  ## Cumartesi — Demo hazırlığı

### 10 dakikalık anlatım planı

| Süre | Göstereceğim ve anlatacağım |
| --- | --- |
| 0:00–1:00 | README'yi, `microgpt_tr/` ve `tests/` klasörlerini gösterip projenin ne yaptığını anlatacağım. |
| 1:00–3:00 | Hafta 1 val loss tablosunu açacağım. Aynı doğrulama kümesinde dört başlıklı Transformer'ın Adam ile 2.2476 val loss verdiğini göstereceğim. |
| 3:00–6:00 | Deney 1'i anlatacağım. Eğitim 1000 adımdan 5000 adıma çıkınca val loss 2.247558'den 2.139195'e düştü. Eğitim yaklaşık 5,9 kat uzun sürdü. |
| 6:00–8:00 | `/docs` ekranından `/health` isteğini göndereceğim. Sonra `/generate` ile üç isim üreteceğim ve `n=500` isteğinin `422` döndürdüğünü göstereceğim. |
| 8:00–10:00 | En zayıf yanım, model sonuçlarının farklı seed'lerde ne kadar değiştiğini sınırlı ölçmemdi. Öğrenme oranını iki seed'de denedim. Bir sonraki çalışmada veri bölmesini sabit tutup diğer deneyleri de birden fazla seed ile tekrarlayacağım. |




### Demoda cevaplayacağım üç teknik soru

**1. `backward()` neden topolojik sıra kullanır?**

Bir değer birden fazla işlemde kullanılabilir. Örneğin `y = x * x + x`
ifadesinde `x`, hem çarpma hem toplama üzerinden gradyan alır.
`build_topo()` işlemleri bağımlılıklarına göre sıralar. `backward()`
bu sırayı tersten dolaşır. Böylece her düğüm, kendisine gelen tüm
gradyan katkıları toplandıktan sonra gradyanını geriye aktarır.

**2. KV cache neden gerekli?**

Model her yeni karakteri üretirken önceki karakterlerin `key` ve
`value` vektörlerine ihtiyaç duyar. KV cache bu vektörleri saklar.
Böylece önceki karakterler için aynı hesapları tekrar yapmak yerine
hazır vektörleri kullanır ve yeni karakterin vektörlerini cache'e ekler.
Her yeni isim boş bir cache ile başlar.

**3. Train loss ile val loss arasındaki fark neyi gösterir?**

Train loss, modelin eğitim isimlerindeki kaybıdır. Val loss,
eğitimde görmediği doğrulama isimlerindeki kaybıdır. Train loss
düşerken val loss yükselirse bu aşırı uyuma işaret edebilir.
Benim 5000 adımlık deneyimde iki loss da düştü. Eğitim loss'u daha
fazla düştüğü için aradaki fark büyüdü. Bu yüzden farkın yanı sıra
iki değerin hangi yönde değiştiğine de baktım.