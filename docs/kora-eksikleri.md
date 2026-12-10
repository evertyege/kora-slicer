# Kora'da eksik olanlar / bulunan kısıtlar (slicer geliştirirken)

## Giderildi (Kora v0.2–v0.3)
- [x] `karekok`, `sin`, `cos`, `tavan`, `taban`
- [x] `metin_ondaliga`, `ondalik_metne(x, basamak)`
- [x] `bol(metin, ayraç)`
- [x] Binary dosya okuma (`dosya_bayt_oku`)
- [x] `için` döngüsü, `kır`, `devam`

## Giderildi (Kora v0.4)
- [x] Başka dosyadan içe aktarılan `yapı` tipleri artık tanınıyor (parser önce tüm dosyalardaki yapı adlarını tarıyor).
- [x] `döndür []`, `ekle(d, [])`, yapı alanı ve işlev argümanı olarak boş dizi: beklenen tipten tiplenir.
- [x] Diziler **referans tipi**: işlev içindeki `ekle` çağıranı etkiler (yapılar hâlâ değerle geçer).
- [x] Global `sabit ADI: tip = ifade`.
- [x] Açık dönüşümler: `tama(x)`, `ondaliga(x)`, `yuvarla(x)` (yarımlar yukarı).
- [x] `dosya_ekle`, `dosya_var_mi`, `girdi_oku`, `cikis`, `rastgele`, `tan/asin/acos/atan2/kuvvet`.
- [x] Hata mesajları dosya adını gösteriyor.

## Hâlâ eksik olanlar
- [ ] Örtük `ondalık` → `tam` dönüşümü hâlâ var (kırpar); yeni kodda `tama()` / `yuvarla()` kullanın.
- [ ] Satır satır akış (stream) yazma yok; büyük çıktılar bellekte birleştirilip `dosya_yaz` ile yazılıyor.
- [ ] Yapılar fonksiyonlara değerle geçiyor (alan değişiklikleri çağırana dönmez).

## Slicer'da yapılabilecek sadeleştirme
Slicer v0.1 bu eksikler yüzünden düz `dizi[ondalık]` + "diziyi geri döndür" kalıbıyla yazıldı. Kora v0.4 ile
`yapı Ucgen`, `yapı Dilim` vb. kullanılarak sadeleştirilebilir; davranış değişmeden yapılmalı (testler korur).
