# Hafta 3 Profil Sonuçları

Adam ile seed 42 kullanarak 100 eğitim adımını `cProfile` ile ölçtüm.
Profil toplam 40.849.016 fonksiyon çağrısı ve 12,399 saniye gösterdi.
Tablolardaki süreler saniye cinsindendir.

## Kendi çalışma süresine göre ilk 10 (tottime)

| Fonksiyon | Çağrı | tottime | cumtime |
|---|---:|---:|---:|
| `value.py:90(build_topo)` | 10318972/100 | 3.695 | 4.667 |
| `value.py:19(__add__)` | 2583010 | 1.734 | 2.233 |
| `value.py:27(__mul__)` | 2552290 | 1.711 | 2.176 |
| `value.py:85(backward)` | 100 | 1.241 | 5.909 |
| `value.py:13(__init__)` | 5433998 | 0.640 | 0.640 |
| `builtins.sum` | 142826 | 0.584 | 5.403 |
| `set.add` | 5767865 | 0.543 | 0.543 |
| `mlp.py:11(<genexpr>)` | 2496420 | 0.474 | 2.519 |
| `train.py:18(train)` | 1 | 0.442 | 12.194 |
| `list.append` | 5771974 | 0.430 | 0.430 |

## Alt çağrılar dahil toplam süreye göre ilk 10 (cumtime)

| Fonksiyon | Çağrı | tottime | cumtime |
|---|---:|---:|---:|
| `builtins.exec` | 38/1 | 0.002 | 12.399 |
| `<string>:1(<module>)` | 1 | 0.000 | 12.398 |
| `runpy:201(run_module)` | 1 | 0.000 | 12.398 |
| `runpy:65(_run_code)` | 1 | 0.000 | 12.375 |
| `__main__.py:1(<module>)` | 1 | 0.000 | 12.375 |
| `cli.py:96(main)` | 1 | 0.000 | 12.229 |
| `train.py:18(train)` | 1 | 0.442 | 12.194 |
| `value.py:85(backward)` | 100 | 1.241 | 5.909 |
| `model.py:62(gpt)` | 670 | 0.051 | 5.681 |
| `builtins.sum` | 142826 | 0.584 | 5.403 |

## Vakit en çok nerede geçiyor ve neden?

Kendi çalışma süresine göre ilk sırada 3,695 saniye ile `build_topo` var.
Bu fonksiyon, geriye yayılımdan önce işlem grafiğini dolaşıyor ve profilde yaklaşık 10,3 milyon çağrıyla görünüyor.
`__add__` ve `__mul__` da milyonlarca kez çalışıyor çünkü model, ağırlık hesaplarını tek tek `Value` nesneleri üzerinden yapıyor.
`backward`ın 5,909 saniyelik toplam süresine `build_topo` da dahil olduğu için bu iki süreyi toplamadım.


## Hız iyileştirmesi

`build_topo` içinde bir düğümün daha önce ziyaret edilip edilmediğini
fonksiyonu çağırmadan önce kontrol ettim. Böylece aynı düğüm için
gereksiz çağrıları azalttım.

| Ölçüm | Önce | Sonra |
|---|---:|---:|
| 100 adımda geçen süre | 4,844 s | 4,498 s |
| Doğrulama loss'u | 2.634737 | 2.634737 |

Her iki koşuda Adam ve seed 42 kullandım. Bu ölçümde toplam süre
0,346 saniye (%7,1) azaldı. Eğitim CSV'leri birebir eşleşti ve
20 testin tamamı geçti.