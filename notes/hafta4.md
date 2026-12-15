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