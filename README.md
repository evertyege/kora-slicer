# kora-slicer

[Kora](https://github.com/evertyege/kora) programlama dilinde yazılmış 3D baskı dilimleyicisi (slicer).
Amaç: STL → G-code, Bambu Lab A1 mini'de gerçekten basılan çıktı.

Bu proje aynı zamanda Kora dilinin gerçek dünya testidir: slicer'ın ihtiyaç duyduğu ama dilde olmayan her özellik önce Kora'ya eklenir, sonra burada kullanılır.

## Yol haritası
- [ ] 1. ASCII STL oku (üçgen listesi)
- [ ] 2. Z düzleminde katman kesiti (üçgen-düzlem kesişimi)
- [ ] 3. Kesit çizgilerini kapalı konturlara birleştir
- [ ] 4. Tek duvarlı çeper için G-code üret
- [ ] 5. **İlk hedef: 20 mm küp, A1 mini'de basılır** (video buraya)
- [ ] 6. Çoklu çeper, dolgu (infill), ilk katman ayarları
- [ ] 7. Binary STL, destek, ayar dosyası

## Kora'ya eklenmesi gerekenler
Bkz. [docs/kora-eksikleri.md](docs/kora-eksikleri.md)

## Başarısız baskı günlüğü
Bkz. [docs/baski-gunlugu.md](docs/baski-gunlugu.md)
