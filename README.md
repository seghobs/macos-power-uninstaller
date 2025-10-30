# 🔥 MacOS Power Uninstaller

**Tam detaylı macOS uninstaller web uygulaması** - Dark gradient temalı, güçlü ve kapsamlı bir uygulama kaldırma aracı.

## ✨ Özellikler

- 🎯 **Tüm yüklü uygulamaları listeler** - Applications, System Applications ve kullanıcı uygulamaları
- 🗑️ **Kapsamlı silme** - Uygulama + tüm ilişkili dosyalar:
  - Application Support dosyaları
  - Cache dosyaları
  - Preferences (plist dosyaları)
  - Log dosyaları
  - Cookies
  - Saved Application State
  - Containers
  - Launch Agents/Daemons
  - Ve daha fazlası...
- 🎨 **Dark gradient tasarım** - Modern ve şık arayüz
- 🔍 **Arama özelliği** - Uygulamaları hızlıca bulun
- 📊 **Detaylı bilgi** - Her uygulama için boyut, versiyon, bundle ID
- ⚡ **Gerçek zamanlı** - İlişkili dosyaları dinamik olarak tarar
- 🛡️ **Sudo yetkisi** - Tüm sistem dosyalarına erişim

## 📋 Gereksinimler

- macOS (Big Sur veya üzeri önerilir)
- Python 3.7+
- Admin/sudo yetkileri

## 🚀 Kurulum

### 1. Bağımlılıkları Yükleyin

```bash
pip3 install -r requirements.txt
```

Veya manuel:

```bash
pip3 install Flask cryptography
```

### 2. Uygulamayı Çalıştırın

```bash
python3 app.py
```

### 3. Tarayıcınızda Açın

```
http://localhost:5000
```

## 📖 Kullanım

### ⚠️ İlk Önce: Şifre Yönetimi (ÖNERİLİR!)

**Artık her işlemde şifre girmenize gerek yok!**

1. Sağ üstteki "⚙️ Ayarlar" butonuna tıklayın
2. macOS şifrenizi girin
3. "✅ Şifreyi Kaydet ve Koru" butonuna basın
4. **Artık tüm işlemler otomatik yapılacak!**

🔒 **Güvenlik:**
- Şifreniz Fernet encryption ile şifrelenip saklanır
- Sadece siz erişebilirsiniz (chmod 600)
- İstediğiniz zaman silebilirsiniz
- Asla plain text olarak saklanmaz

### Uygulama Listesi
1. Uygulama başladığında otomatik olarak tüm uygulamalar taranır
2. Her uygulama için isim, konum, boyut ve versiyon bilgisi gösterilir
3. 🔄 Yenile butonu ile listeyi güncelleyebilirsiniz
4. 🔍 Arama kutusu ile istediğiniz uygulamayı bulabilirsiniz

### Uygulama Silme
1. Silmek istediğiniz uygulamanın kartına tıklayın
2. Detay modalında şunları görürsünüz:
   - Uygulama bilgileri
   - **Silinecek tüm ilişkili dosyalar**
   - Her dosyanın konumu ve boyutu
3. Şifre alanı:
   - ✅ **Şifre kaydettiyseniz:** Alan boş bırakabilirsiniz (otomatik kullanılacak)
   - ⚠️ **Şifre kaydetmediyseniz:** macOS şifrenizi girin
4. "🗑️ TAMAMEN SİL" butonuna basın
5. Onay verin (⚠️ Geri alınamaz!)
6. İşlem tamamlanınca sonuç ekranı gösterilir

## ⚠️ ÖNEMLİ UYARILAR

### Sudo Yetkisi
Bu uygulama **sudo yetkisi** gerektirir çünkü:
- Sistem dizinlerine erişim gerekir
- Korumalı dosyaları silmek gerekir
- `/Library` dizinlerindeki dosyalara erişim gerekir

**🎯 İPUCU:** Şifrenizi ayarlardan kaydederseniz, bir daha girmenize gerek kalmaz!

### Güvenlik
- ⚠️ Bu araç **çok güçlüdür** - yanlış uygulamayı silmeyin!
- ⚠️ **Sistem uygulamalarını** (System Applications) silmek tehlikelidir
- ⚠️ Silme işlemi **GERİ ALINAMAZ**
- ⚠️ Mutlaka hangi dosyaların silineceğini **kontrol edin**
- ✅ Önemli verilerinizi yedekleyin

### Silinmeyecek Uygulamalar
macOS'un **System Integrity Protection (SIP)** özelliği bazı kritik sistem dosyalarını korur. Bu dosyalar silinemez ve hata verir (normal davranıştır).

## 🎨 Tasarım

- **Dark gradient** - Mor, lacivert, koyu tonlar
- **Glassmorphism** - Şeffaf, bulanık arka planlar
- **Smooth animations** - Yumuşak geçişler
- **Responsive** - Her ekran boyutunda çalışır

## 📁 Proje Yapısı

```
uninstallers/
├── app.py                  # Flask backend
├── requirements.txt        # Python bağımlılıkları
├── README.md              # Bu dosya
├── templates/
│   └── index.html         # Ana sayfa
└── static/
    ├── css/
    │   └── style.css      # Tüm stiller
    └── js/
        └── app.js         # Frontend JavaScript
```

## 🔧 Teknik Detaylar

### Backend (Python/Flask)
- `MacAppManager` sınıfı ile uygulama yönetimi
- `/Applications`, `~/Applications`, `/System/Applications` tarama
- plist dosyalarından uygulama bilgilerini okuma
- İlişkili dosyaları bulma algoritması:
  - Uygulama adı ile eşleşme
  - Bundle ID ile eşleşme
  - 15+ farklı konumda arama
- `subprocess` ile sudo komutları çalıştırma

### Frontend (Vanilla JS)
- Fetch API ile asenkron iletişim
- Modal tabanlı UI
- Dinamik DOM manipülasyonu
- Real-time arama filtreleme

### Silinen Dosya Konumları
```
~/Library/Application Support/[app]
~/Library/Caches/[app]
~/Library/Preferences/[app].plist
~/Library/Logs/[app]
~/Library/Cookies/[app]
~/Library/WebKit/[app]
~/Library/Saved Application State/[app]
~/Library/Containers/[app]
~/Library/Group Containers/[group]
/Library/Application Support/[app]
/Library/Caches/[app]
/Library/Preferences/[app].plist
/Library/LaunchAgents/[app]
/Library/LaunchDaemons/[app]
/Library/PrivilegedHelperTools/[app]
```

## 🐛 Sorun Giderme

### "Permission denied" hatası
- Uygulamayı `sudo python3 app.py` ile çalıştırın
- VEYA tarayıcıda silme işlemi sırasında Terminal'de sudo şifrenizi girin

### Bazı dosyalar silinmiyor
- Normal! SIP korumalı sistem dosyaları silinemez
- Bazı dosyalar başka uygulamalar tarafından kullanılıyor olabilir

### Uygulama çok yavaş
- Normal! 100+ uygulama varsa tarama zaman alabilir
- İlişkili dosya taraması de detaylı olduğu için 2-5 saniye sürebilir

## 🚨 Sorumluluk Reddi

Bu araç **eğitim amaçlıdır**. Kullanımından doğacak veri kaybı veya sistem hasarından **geliştirici sorumlu değildir**.

- ⚠️ Kendi sorumluluğunuzda kullanın
- ⚠️ Önemli verileri yedekleyin
- ⚠️ Sistem uygulamalarını silmeyin
- ⚠️ Ne yaptığınızı bilmiyorsanız **KULLANMAYIN**

## 📝 Lisans

Bu proje açık kaynak kodludur. İstediğiniz gibi kullanabilir, değiştirebilir ve dağıtabilirsiniz.

## 🎯 İyileştirme Fikirleri

- [ ] Batch uninstall (çoklu seçim)
- [ ] Backup/restore özelliği
- [ ] Quarantine (karantina) - silmeden önce yedekleme
- [ ] Uygulama kullanım istatistikleri
- [ ] Duplicate finder
- [ ] Auto-start on boot opsiyonu
- [ ] CLI versiyonu

---

**Made with 🔥 for macOS power users**
