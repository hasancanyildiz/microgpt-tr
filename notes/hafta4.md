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