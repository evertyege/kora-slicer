# Kora'da eksik olanlar / bulunan kısıtlar (slicer geliştirirken)

## Giderildi (Kora v0.2–v0.3)
- [x] `karekok`, `sin`, `cos`, `tavan`, `taban`
- [x] `metin_ondaliga`, `ondalik_metne(x, basamak)`
- [x] `bol(metin, ayraç)`
- [x] Binary dosya okuma (`dosya_bayt_oku`)
- [x] `için` döngüsü, `kır`, `devam`

## Slicer yazarken bulunan, henüz giderilmeyenler
- [ ] **Başka dosyadan içe aktarılan `yapı` tipi, kullanan dosyada tanınmıyor** ("Geçersiz tip").
      Parser her dosyayı tek başına ayrıştırdığı için yapı adları dosyalar arası bilinmiyor.
      Bu yüzden slicer yapı kullanmaz; her şey düz `dizi[ondalık]`.
- [ ] `döndür []` boş dizi literali dönüş tipini bilmiyor (`dizi[tam]` varsayıyor); önce tipli bir
      yerel boş dizi tanımlayıp onu döndürmek gerekiyor.
- [ ] Diziler ve yapılar fonksiyonlara değer olarak geçiyor: çağrılan fonksiyondaki `ekle` çağıranı
      etkilemiyor (eleman ataması etkiliyor). Çözüm: diziyi geri döndürmek. Referans/işaretçi geçişi
      dile eklenebilir.
- [ ] Global sabit yok.
- [ ] `ondalık` → `tam` dönüşümü örtük (kırpma); açık bir `tam(x)` / `yuvarla(x)` yerleşiği olmalı.
- [ ] Dosyaya ekleme (append) ve satır satır yazma yok; büyük çıktılar bellekte birleştiriliyor.
- [ ] Hata mesajları dosya adını göstermiyor (çok dosyalı projede hangi dosya belli olmuyor).
