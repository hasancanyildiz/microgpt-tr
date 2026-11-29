# Hafta 1 Notları

## Gün 0 doğrulamaları

- Yeni dal: git branch --show-current çıktısı ay4-paketleme.
- Sanal ortam: which python çıktısı /mnt/c/Users/hyild/Documents/microgpt-tr/.venv/bin/python.
- Paket iskeleti: microgpt_tr ve tests klasörleriyle microgpt_tr/__init__.py oluşturuldu.
- pyproject.toml proje köküne eklendi.
- Geliştirme paketleri: pytest 9.2.0, FastAPI 0.165.0, Uvicorn 0.54.0 ve HTTPX 0.28.1.
- tmux sürümü: 3.6.
- Duman testi: pytest -q sonucu 1 passed in 0.20s.
- .gitignore kontrolünde .venv/ ve .pytest_cache/ kurallarının çalıştığı görüldü.
- Gün 0 commit sonrası git status temizdi.

## Gün 1 Pazartesi-Salı

- Veri hazırlığı: 1.100 satırdan 1.086 benzersiz isim kaldı; 14 tekrar kaldırıldı.
- Seed 42 ile bölme: train 896, val 100, test 90.
- Tokenizer kontrolü: hüseyin, ömer ve süleyman encode/decode sonrasında aynı kaldı.
- Bigram kontrolü: BOS olasılıkları toplamı 1.0; train kümesinde 5.997 geçiş sayıldı.

## Gün 2 Çarşamba-Perşembe

- Ay 3 notebook'ları incelendi; Value, MLP ve Transformer kodları modüllere uyarlandı.
- Value gradyan kontrolü geçti: sonuç 15, gradyan 8.
- MLP kontrolü geçti: 30 logit, olasılık toplamı yaklaşık 1, 3424 parametre.
- Transformer seed ve KV cache kontrolleri geçti; iki token sonrası cache uzunluğu 2, yeni cache boş.

## Cuma

- eval.py eklendi; loss, isim başına değil tahmin token'ı başına hesaplanıyor.
- Counting, MLP ve Transformer için val/test değerlendirmesi çalıştı.
- Sonuçları görmeden önceki val loss tahminim, en düşükten en yükseğe: Transformer 4 başlık Adam, Transformer 4 başlık SGD, Attention 1 başlık, MLP, Counting.
- Tahmin gerekçem: Adam'ın uyarlamalı güncellemeleri ve Transformer'ın bağlam kullanımı loss'u düşürebilir; Counting yalnızca ardışık token geçişlerini kullanır.
- train.py tek adımlık MLP/Transformer ve 1000 adımlık deney koşularında çalıştı; eğitim eğrileri runs klasörüne yazıldı.

## Cumartesi

- Beş modelin loss tablosu ve sonuç yorumu README'ye eklendi.
- Google ML Crash Course'taki train, validation ve test ayrımı ile aşırı uyum konuları haftalık rapor için özetlendi.
- LeetCode 3, Python'da kaydırmalı pencereyle çözüldü. Zaman O(n), ek bellek O(min(n, k)).

## Pazar

- Temiz klonda `python -m microgpt_tr.eval` tek komutla beş modelin tablosunu üretti. Train ve val loss değerlerinin tamamı README ile dört ondalık basamakta eşleşti ve ±0.001 kabul koşulu karşılandı.
- LeetCode 49'u Python'da çözdüm. Anagramları doğrudan gruplamak için her kelimenin sıralanmış harflerini sözlük anahtarı olarak kullandım.
- İlk fikrim bütün kelime çiftlerini karşılaştırmaktı. Girdi büyüdükçe karşılaştırma sayısının hızla arttığını gördüm.
- Anagramlarda harflerin kaç kez geçtiğinin de önemli olduğunu öğrendim.
- Modelleri karşılaştırırken tek bir eğitim adımının loss'u yerine aynı doğrulama kümesindeki token başına ortalama loss'u kullandım.
