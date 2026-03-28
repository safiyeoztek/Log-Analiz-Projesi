# Log Analiz Projesi

### Bu proje, sistem günlüklerini (log dosyalarını) analiz ederek anlamlı istatistikler üreten Python tabanlı bir komut satırı aracıdır. 

### Amaç: Dosya sistemindeki verileri anlamlandırmak, string operasyonlarını ve fonksiyonel programlama mantığını pekiştirmek.

---

## Özellikler

**Dosya Okuma:** `system.log` dosyasını satır satır tarar.
**Akıllı Filtreleme:** Logları türlerine göre (`INFO`, `WARNING`, `ERROR`) ayırır.
**İstatistiksel Rapor:** Hangi türden kaç adet kayıt olduğunu hesaplar.
**Hata Yakalama:** Dosya bulunamadığında veya bozuk olduğunda kullanıcıyı uyarır.
**Büyük/Küçük Harf Duyarsızlığı:** Logların yazım şekline bakmaksızın analiz yapar.

---

## Proje Yapısı

* `log_analiz.py` -> Ana uygulama kodu.
* `system.log` -> Analiz edilecek örnek veri dosyası.
* `README.md` -> Proje dökümantasyonu.

---

## Nasıl Çalıştırılır?

1.  Bilgisayarında **Python 3.x** kurulu olduğundan emin ol.
2.  Terminali (veya Git Bash) proje klasöründe aç.
3.  Aşağıdaki komutu çalıştır:

```bash
python log_analiz.py
```
