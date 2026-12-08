# Hafta 3 Notları

## Pazartesi–Salı: Profil çıkarma ve hız

- 100 adımlık eğitimi `cProfile` ile inceledim. `pstats` tablolarını ve yorumumu `profile.md` dosyasına ekledim.
- `build_topo` içinde daha önce ziyaret edilen düğümler için gereksiz çağrıları azalttım.
- Adam ve seed 42 ile ölçülen süre 4,844 saniyeden 4,498 saniyeye düştü.
- Doğrulama loss'u 2.634737 kaldı ve 100 adımın loss değerleri birebir eşleşti.
- `python -m pytest -q` sonucu: 20 test geçti.