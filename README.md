# kora-slicer

[Kora](https://github.com/evertyege/kora) programlama dilinde yazılmış 3B baskı dilimleyicisi (slicer): **STL → G-code**.
Kodun tamamı Kora ile yazıldı; Kora derleyicisi onu C99'a çevirir, yani dilimleme yerel hızda çalışır
(160 bin üçgenli model ~0,3 saniyede dilimlenir).

> Bu proje aynı zamanda Kora dilinin gerçek dünya testidir. Slicer'ın ihtiyaç duyduğu özellikler
> (matematik, ondalık okuma/yazma, `bol`, binary dosya okuma) önce Kora'ya eklendi.

## Ne yapıyor
- ASCII ve **binary STL** okur (otomatik algılar)
- Modeli yatağın ortasına yerleştirir, tabanı Z=0'a indirir
- Katman kesiti: üçgen–düzlem kesişimi, yönlendirilmiş kapalı konturlar (delikler dahil)
- Çok duvarlı çeper (miter ofset), duvarlar içten dışa basılır
- 45° dolgu (alt/üst katmanlarda dolu, aralarda yüzdeli), katmanlar arası dönüşümlü yön
- Geri çekme (retraction), ilk katman yavaş, 3. katmanda fan
- **Skirt (`etek`) ve Brim (`kenar`):** İlk katmanda nozul temizleme eteği ve yapışma kenarı
- G-code: göreli ekstrüzyon, sabit basamaklı sayılar, özet (filament, süre)

## Kurulum ve kullanım
Gereksinimler: Python 3.10+, GCC/Clang ve [Kora](https://github.com/evertyege/kora) (bu klasörün yanına `kora` adıyla klonla).

```bash
git clone https://github.com/evertyege/kora ../kora
python derle.py                       # kora-slicer(.exe) üretir
./kora-slicer ornekler/kup20.stl cikti.gcode
./kora-slicer model.stl cikti.gcode dolgu=20 duvar=3 katman=0.16
```

Ayarlar: `katman` `cizgi` `duvar` `ust` `dolgu` `nozul` `yatak` `hiz1` (ilk katman) `hizd` (duvar) `hizi` (dolgu)
`cap` (filament çapı) `geri` (geri çekme mm) `orta_x` `orta_y` `akis` `etek` (skirt tur, varsayılan 1) `etek_mesafe` (mm, varsayılan 4.0) `kenar` (brim tur, varsayılan 0).
Kendi başlangıç/bitiş G-code'unu kullanmak için: `baslangic=dosya.gcode bitis=dosya.gcode`.

## Bambu Lab (A1 Mini) için `.gcode.3mf` Paketleme
Bambu Studio ham `.gcode` dosyalarını doğrudan yazıcıya göndermez; `araclar/bambu_3mf.py` ile `.gcode.3mf` paketine çevirebilirsin:

```bash
./kora-slicer ornekler/kup20.stl cikti.gcode baslangic=profiller/a1_mini_baslangic.gcode bitis=profiller/a1_mini_bitis.gcode etek=1 kenar=4
python araclar/bambu_3mf.py cikti.gcode -o cikti.gcode.3mf
```
Hazır paketlenmiş örnek: [ornekler/kup20_a1_mini.gcode.3mf](ornekler/kup20_a1_mini.gcode.3mf).

## Yazdırmadan önce MUTLAKA önizle
```bash
python araclar/gcode_onizle.py cikti.gcode 0 10 50 -o onizleme.png
```
Katman çizimi ve filament/sınır özetini verir. Örnek (20 mm küp, katman 0 / 50 / 99):

![küp](docs/onizleme-kup.png)

## Durum ve bilinen sınırlar
- [x] STL oku (ASCII + binary) · [x] katman kesiti · [x] duvarlar · [x] dolgu · [x] G-code
- [ ] **Gerçek yazıcıda doğrulanmadı.** İlk baskı: elini durdurma tuşunda tut, ilk katmanı izle.
      Varsayılan başlangıç G-code'u genel (Marlin tarzı) bir dizidir; Bambu Lab makinelerinin kendi
      başlangıç dizisi (kalibrasyon, tabla seviyeleme) farklıdır. Gerekirse Bambu Studio'dan aldığın
      başlangıç G-code'unu `baslangic=` ile ver.
- Üst/alt yüzeyler "son N katman" kuralıyla bulunur; eğimli yüzeylerde (küre tepesi gibi) gerçek üst yüzey
  tespiti yok, o bölgelerde dolgu seyrek kalır.
- Destek yapısı, köprü, sıcaklık/hız kule testleri yok.
- Dış çeper ofseti basit miter birleşimdir; çok ince duvarlı/keskin modellerde çöken halka atılır.

## Testler
```bash
python -m unittest discover -s testler -v
```
Küp (ASCII = binary), delikli tüp (delik korunuyor mu), L şekli (içbükey köşe), %100 dolgunun hacmi,
hatalı girdi kontrol edilir.

## Yapı
```
src/geo.kora     ortak yardımcılar (yuvarla, anahtar, birleştirme)
src/stl.kora     STL okuyucu (ASCII + binary, float32 çözme)
src/kesit.kora   üçgen–düzlem kesişimi, sıralama, halka kurma
src/cevre.kora   çeper ofseti, dolgu çizgileri
src/gcode.kora   G-code üretimi
src/ana.kora     komut satırı ve katman döngüsü
```

Kora'da bulunan kısıtlar için [docs/kora-eksikleri.md](docs/kora-eksikleri.md), başarısız/başarılı baskı
kayıtları için [docs/baski-gunlugu.md](docs/baski-gunlugu.md).

Lisans: MIT
