
Bu proje, bir CSV dosyasındaki verileri işleyen ve çeşitli çıktılar üreten bir Python uygulamasıdır.  

## Proje Amacı

- CSV dosyasındaki ham verileri okumak
- Verileri temizlemek (boşlukları temizlemek, gerekli kolonları kontrol etmek)
- Temizlenmiş veriyi JSON formatında kaydetmek
- Verilerden basit istatistikler oluşturmak ve JSON olarak kaydetmek
- İstatistiklere dayalı bir raporu `.txt` dosyası olarak oluşturmak

Projede **modüler bir yapı** kullanılmıştır: `src` klasörü altında tüm modüller ve dekoratörler yer alır.

## Kullanılan Teknolojiler

- Python 3.13
- pathlib, csv, json (standart kütüphaneler)
- Fonksiyon dekoratörleri (`timer`, `required_column`) ile veri işleme süreçlerinin takibi

## Klasör Yapısı

<img width="369" height="374" alt="Ekran görüntüsü 2025-11-03 211801" src="https://github.com/user-attachments/assets/9ab825b9-056b-47f3-9a29-5cbf2890c273" />

## Proje Çıktısı

<img width="870" height="175" alt="Ekran görüntüsü 2025-11-03 212732" src="https://github.com/user-attachments/assets/50e4b997-da0e-4e27-8b6b-62a67f1c2b7a" />
