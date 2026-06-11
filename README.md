# 🚀 Terminal Tabanlı API Destekli Bilgi Yarışması (CLI Quiz Bot)

Bu proje, terminal üzerinden çalışan, internet üzerinden dinamik olarak bilgisayar bilimi ve yazılım soruları çeken interaktif bir bilgi yarışması (Quiz) uygulamasıdır. Kullanıcıların yazılım bilgisini test ederken, yanlış yapılan soruları açıklamalarıyla birlikte bir metin dosyasına kaydederek "tekrar edilmesi gerekenler" listesi oluşturur.

## 🌟 Özellikler

* **Dinamik Veri Çekme:** Soruları statik olarak tutmak yerine [Open Trivia Database (OpenTDB)](https://opentdb.com/) API'sini kullanarak her seferinde rastgele sorular getirir.
* **Otomatik Karıştırma:** API'den gelen doğru ve yanlış şıkları her soruda rastgele karıştırarak (shuffle) ezbere dayalı cevaplamayı engeller.
* **Hata Loglama (File I/O):** Yanlış cevaplanan soruları ve doğru cevaplarını otomatik olarak `tekrar_edilmesi_gerekenler.txt` dosyasına kaydeder.
* **Kullanıcı Dostu Girdi:** Terminaldeki boşluk ve büyük/küçük harf hatalarını tolere eden giriş (input) temizleme mekanizmasına sahiptir.

## 🛠️ Kullanılan Teknolojiler

* **Python 3.x**
* **Requests Kütüphanesi** (HTTP GET istekleri için)
* **Random & HTML Modülleri** (Şık karıştırma ve veri temizleme için)

