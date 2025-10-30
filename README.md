<div align="center">

# 🔥 MacOS Power Uninstaller

### *Tüm İzleri Sil, Sistemi Temizle, Kontrol Senin Elinde!*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![macOS](https://img.shields.io/badge/macOS-Big_Sur+-black.svg)](https://www.apple.com/macos/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

**Profesyonel macOS temizleme aracı** - Akllı şifre yönetimi, derin uygulama temizliği ve tarayıcı geçmiş silici

[Özellikler](#-özellikler) • [Kurulum](#-kurulum) • [Kullanım](#-kullanım) • [Ekran Görüntüleri](#-ekran-görüntüleri) • [Güvenlik](#-güvenlik)

<img src="https://img.shields.io/badge/Made%20with-❤️-red" alt="Made with love">
<img src="https://img.shields.io/badge/Powered%20by-Flask-lightgrey" alt="Flask">
<img src="https://img.shields.io/badge/UI-Dark%20Gradient-purple" alt="Dark UI">

---

</div>

## ✨ Özellikler

<table>
<tr>
<td width="50%" valign="top">

### 🔒 Akllı Şifre Yönetimi
- **Bir kere kaydet, sürekli kullan** - Artık her işlemde şifre girmene gerek yok!
- **Fernet Encryption** - Askeri seviye şifreleme
- **chmod 600** - Sadece sen erişebilirsin
- **Anlık Silme** - İstediğin zaman kaldırabilirsin
- **Şifre Testi** - Yanlış şifre kaydedilmez

### 📦 Derin Uygulama Temizliği
- **15+ Farklı Konum** tarama
- **Tüm İlişkili Dosyalar** otomatik bulunur:
  ```
  • Application Support  • Preferences
  • Cache              • Logs
  • Cookies            • Containers
  • Launch Agents      • WebKit Data
  • Saved States       • Group Containers
  ```
- **Bundle ID Tracking** - Gizli dosyaları bile bulur
- **Boyut Hesaplama** - Ne kadar yer kaçaracağını gör

</td>
<td width="50%" valign="top">

### 🌍 Tarayıcı Geçmiş Silici
**3 Major Tarayıcı Desteği:**
- 🟢 Google Chrome
- 🔵 Safari  
- 🟠 Firefox

**Site Bazında TAM Temizlik:**
```
✓ History Records
✓ Cookies & Sessions
✓ Cache Files
✓ Local Storage
✓ Session Storage
✓ IndexedDB
✓ Service Workers
✓ Form Data
```

### 🎨 Modern UI/UX
- **Dark Gradient Theme** - Göz yormuyor
- **Glassmorphism** - Şeffaf efektler
- **Smooth Animations** - Akıcı geçişler
- **Responsive Design** - Her ekranda mükemmel
- **Real-time Search** - Anlık arama sonuçları

</td>
</tr>
</table>

---

## 💻 Sistem Gereksinimleri

<table>
<tr>
<td><b>🍎 İşletim Sistemi</b></td>
<td>macOS Big Sur (11.0) veya daha yeni</td>
</tr>
<tr>
<td><b>🐍 Python</b></td>
<td>3.7 veya daha yeni</td>
</tr>
<tr>
<td><b>🔑 İzinler</b></td>
<td>Admin / sudo yetkileri</td>
</tr>
<tr>
<td><b>💾 Disk Alanı</b></td>
<td>~20MB (venv dahil)</td>
</tr>
<tr>
<td><b>🎯 Port</b></td>
<td>4747 (değiştirilebilir)</td>
</tr>
</table>

---

## 🚀 Hızlı Başlangıç

### 📦 Otomatik Kurulum (En Kolay)

```bash
# Repoyu klonla
git clone https://github.com/seghobs/macos-power-uninstaller.git
cd macos-power-uninstaller

# Çift tıklama ile başlat!
open Başlat.command
```

> ✅ **Başlat.command** otomatik olarak:
> - Python3 kontrolü yapar
> - Virtual environment oluşturur
> - Bağımlılıkları yükler
> - Uygulamayı başlatır
> - Tarayıcıyı açar

### 🔧 Manuel Kurulum

<details>
<summary><b>Tıkla: Manuel kurulum adımlarını gör</b></summary>

#### 1️⃣ Bağımlılıkları Yükle

```bash
# Tüm bağımlılıklar
pip3 install -r requirements.txt

# VEYA tek tek
pip3 install Flask==3.0.0
pip3 install cryptography==41.0.7
```

#### 2️⃣ Uygulamayı Başlat

```bash
python3 app.py
```

#### 3️⃣ Tarayıcıda Aç

Otomatik açılmazsa:
```
http://localhost:4747
```

</details>
```

---

## 📖 Kullanım Kılavuzu

### 🎯 Adım 1: Şifre Yönetimi (Şiddetle Önerilir!)

> 🔥 **Tek Seferlik Kurulum** - Bir daha asla şifre girmene gerek kalmaz!

<table>
<tr>
<td width="50%">

**🛠️ Kurulum:**

1. 🔘 "⚙️ Ayarlar" butonuna tıkla
2. 🔑 macOS şifreni gir
3. 💾 "✅ Şifreyi Kaydet" butonuna bas
4. ✅ **HAZIR!** Artık otomatik!

</td>
<td width="50%">

**🔒 Güvenlik:**

- ✅ Fernet encryption
- ✅ chmod 600 izinleri
- ✅ İstediğinde sil
- ✅ Hiçbir yerde plain text yok

</td>
</tr>
</table>

<div align="center">

```diff
+ Şifre kaydedildi mi? = Sürekli otomatik silme işlemleri!
- Şifre kaydedilmedi mi? = Her seferinde şifre sormaca oyunu...
```

</div>

### 📺 Adım 2: Uygulama Temizleme

<details>
<summary><b>📦 Uygulama Silme - Tıkla: Detayları Gör</b></summary>

#### 🔍 Uygulama Bulma
```
1. Otomatik tarama başlar (100+ uygulama)
2. 🔍 Arama kutusu ile filtrele
3. 🔄 Yenile butonu ile güncelle
```

#### 🗑️ Silme İşlemi
```
1. 📌 Uygulama kartına tıkla
2. 📊 Detaylı bilgileri gör:
   • Uygulama boyutu
   • Versiyon bilgisi
   • Bundle ID
   • TÜM ilişkili dosyalar listesi
   • Her dosyanın konumu ve boyutu

3. 🔒 Şifre:
   ✅ Kayıtlıysa: Boş bırak (otomatik)
   ⚠️ Kayıtlı değilse: Şifreni gir

4. 🔴 "🗑️ TAMAMEN SİL" butonuna bas
5. ✅ Onay ver (geri alınamaz!)
6. 🎉 Sonuç ekranında ne silindiğini gör
```

**Silinen Dosya Örnekleri:**
```bash
/Applications/Example.app
~/Library/Application Support/Example/
~/Library/Caches/com.example.app/
~/Library/Preferences/com.example.app.plist
~/Library/Logs/Example/
~/Library/Containers/com.example.app/
/Library/LaunchAgents/com.example.agent.plist
# ... ve daha fazlası
```

</details>

### 🌍 Adım 3: Tarayıcı Geçmiş Temizleme

<details>
<summary><b>🧹 Site Bazlı Temizlik - Tıkla: Detayları Gör</b></summary>

#### 🔍 Site Bulma
```
1. "🌍 Tarayıcı Geçmişi" sekmesine geç
2. Otomatik tarama başlar (Chrome, Safari, Firefox)
3. Domain bazlı gruplama yapılır
4. Ziyaret sayısı ve son ziyaret tarihi gösterilir
```

#### 🧹 Temizleme İşlemi
```
1. 🎯 Temizlemek istediğin siteye tıkla
2. 📊 Ne silineceğini gör:
   ✓ Tarayıcı geçmişi
   ✓ Çerezler (cookies)
   ✓ Cache dosyaları
   ✓ Local Storage
   ✓ Session Storage
   ✓ IndexedDB
   ✓ Service Workers
   ✓ Form Data

3. 🔒 Şifre (kaydettiysen boş bırak)
4. 🧹 "TÜM VERİLERİ TEMİZLE" butonuna bas
5. ✅ Onay ver
6. 🎉 Site sanki hiç ziyaret edilmemiş gibi!
```

**⚠️ DİKKAT:** Tarayıcılar otomatik kapatılır!

</details>

---

## 🔒 Güvenlik & Uyarılar

<div align="center">

### ⚠️ ÖNEMLİ: Bu Araç Çok Güçlüdür!

</div>

<table>
<tr>
<td width="50%" bgcolor="#2d2d2d">

### ✅ GÜVENLİK ÖZELLİKLERİ

**🔐 Şifre Koruması:**
- Fernet encryption (AES-128)
- PBKDF2 key derivation
- chmod 600 file permissions
- No plain-text storage
- Sudo validation before save

**🛡️ SIP Koruması:**
- System Integrity Protection saygısı
- Kritik sistem dosyaları korunur
- Hatalı silme engellenir

**🔍 Onay Mekanizmaları:**
- Her silme işlemi için onay
- Silinecek dosyaların tam listesi
- Boyut bilgisi önizlemesi

</td>
<td width="50%" bgcolor="#2d2d2d">

### ⚠️ UYARILAR

**🚨 Kritik:**
- ❌ Silme işlemi **GERİ ALINAMAZ**
- ❌ Sistem uygulamalarını **SİLMEYİN**
- ❌ Backup almadan **KULLANMAYIN**

**📊 Önce Kontrol Et:**
- ✅ Ne silineceğini okuyun
- ✅ Uygulamanın ne işe yaradığını bilin
- ✅ Önemli verileri yedekleyin

**🛠️ Sudo Yetkisi:**
- Admin şifresi gerekir
- Sistem dizinlerine erişim için
- `/Library` klasörlerine ulaşmak için
- **İPUCU:** Ayarlardan kaydet, sürekli sorma!

</td>
</tr>
</table>

<div align="center">

```diff
! Sorumluluk: Bu aracı kendi riskinizle kullanırsınız.
! Veri kaybı veya sistem hasarlarından geliştirici sorumlu değildir.
```

</div>

---

## 🎨 Tasarım & UI

<div align="center">

### Modern Dark Gradient Tema

<table>
<tr>
<td align="center" width="25%">
<b>🌌 Gradient</b><br/>
<sub>Mor → Lacivert</sub>
</td>
<td align="center" width="25%">
<b>💎 Glassmorphism</b><br/>
<sub>Şeffaf Efektler</sub>
</td>
<td align="center" width="25%">
<b>⚡ Animations</b><br/>
<sub>Smooth Transitions</sub>
</td>
<td align="center" width="25%">
<b>📱 Responsive</b><br/>
<sub>Tüm Ekranlar</sub>
</td>
</tr>
</table>

**Renk Paleti:**
```css
🔵 Primary:   #667eea → #764ba2
🔴 Danger:    #f85032 → #e73827
🟢 Success:   #4ecdc4 → #3ba39b
⚫ Background: #0f0c29 → #302b63 → #24243e
```

</div>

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

---

## 🎯 Gelecek Özellikler

<details>
<summary><b>💡 Planlanmış Özellikler - Tıkla</b></summary>

### v2.1.0
- [ ] 📦 **Batch Uninstall** - Çoklu uygulama seçimi
- [ ] 💾 **Smart Backup** - Otomatik yedekleme
- [ ] 📈 **Disk Analyzer** - Disk alanı analizi  
- [ ] 🗓️ **Schedule Cleanup** - Zamanlanmış temizlik

### v2.2.0
- [ ] 📦 **Quarantine Mode** - Silmeden önce karantina
- [ ] 📋 **Activity Log** - Detaylı log kaydı
- [ ] 📄 **Export Report** - PDF/CSV rapor
- [ ] 🔔 **Notifications** - macOS bildirimleri

### v3.0.0
- [ ] 🎨 **Theme Switcher** - Farklı temalar
- [ ] 🌐 **Multi-language** - İngilizce desteği
- [ ] 📊 **Statistics** - Kullanım istatistikleri
- [ ] 🛡️ **Touch ID** - Biometric auth
- [ ] 🔧 **CLI Tool** - Terminal versiyonu

</details>

---

## 🤝 Katkıda Bulunun

<div align="center">

Katkılarınızı bekliyoruz! 🎉

[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=for-the-badge)](http://makeapullrequest.com)

</div>

### Nasıl Katkıda Bulunurum?

1. 🍴 **Fork** edin
2. 🌱 **Branch** oluşturun (`git checkout -b feature/AmazingFeature`)
3. ✨ **Commit** edin (`git commit -m 'Add some AmazingFeature'`)
4. 🚀 **Push** edin (`git push origin feature/AmazingFeature`)
5. 📨 **Pull Request** açın

---

<div align="center">

## 💬 İletişim & Destek

**Proje beğendiyseniz ⭐ vermeyi unutmayın!**

<table>
<tr>
<td align="center">
<a href="https://github.com/seghobs/macos-power-uninstaller/issues">
<img src="https://img.shields.io/badge/Issues-Report%20Bug-red?style=for-the-badge&logo=github" />
</a>
</td>
<td align="center">
<a href="https://github.com/seghobs/macos-power-uninstaller/discussions">
<img src="https://img.shields.io/badge/Discussions-Ask%20Question-blue?style=for-the-badge&logo=github" />
</a>
</td>
<td align="center">
<a href="https://github.com/seghobs">
<img src="https://img.shields.io/badge/GitHub-@seghobs-black?style=for-the-badge&logo=github" />
</a>
</td>
</tr>
</table>

---

### Made with 🔥 and ❤️ for macOS Power Users

**v2.0.0** | © 2025 | [GitHub](https://github.com/seghobs/macos-power-uninstaller)

<img src="https://img.shields.io/github/stars/seghobs/macos-power-uninstaller?style=social" />
<img src="https://img.shields.io/github/forks/seghobs/macos-power-uninstaller?style=social" />
<img src="https://img.shields.io/github/watchers/seghobs/macos-power-uninstaller?style=social" />

---

**🚀 Happy Cleaning! 🧹**

</div>
