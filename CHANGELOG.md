# 🔥 MacOS Power Uninstaller - Değişiklik Günlüğü

## v2.0.0 - Şifre Yönetimi Güncellemesi

### ✨ Yeni Özellikler

#### 🔒 Akıllı Şifre Yönetimi
- **Tek Seferlik Şifre:** Artık her işlemde şifre girmenize gerek yok!
- **Güvenli Saklama:** Şifreniz Fernet encryption ile şifrelenip `~/.uninstaller_config.enc` dosyasına kaydedilir
- **Otomatik Kullanım:** Kaydedilen şifre tüm işlemlerde otomatik kullanılır
- **Kolayca Yönetim:** İstediğiniz zaman kaydedilen şifreyi silebilirsiniz

#### ⚙️ Web Uygulama Ayarları
- **Ayarlar Bölümü:** Yeni "⚙️ Ayarlar" butonu eklendi
- **Şifre Durumu:** Şifrenizin kaydedilip kaydedilmediğini görebilirsiniz
- **Görsel Geri Bildirim:** Status badge'leri ile anlık durum kontrolü
- **Güvenlik Notları:** Şifrenizin nasıl saklandığını detaylı açıklama

### 🔐 Güvenlik İyileştirmeleri

1. **Fernet Encryption:** 
   - Asimetrik şifreleme ile maksimum güvenlik
   - Şifre asla plain text olarak saklanmaz

2. **File Permissions:**
   - Config dosyası: `chmod 600` (sadece siz okuyabilirsiniz)
   - Key dosyası: `chmod 600` (sadece siz erişebilirsiniz)

3. **Şifre Doğrulama:**
   - Kaydetmeden önce şifreniz test edilir
   - Yanlış şifre kaydedilmez

4. **Session Management:**
   - Flask session yönetimi
   - Güvenli secret key

### 🎨 UI/UX İyileştirmeleri

- **Dual Button Header:** Ayarlar ve Kapat butonları yan yana
- **Modern Settings Modal:** Kullanıcı dostu ayarlar sayfası
- **Smart Password Fields:** Şifre kayıtlıysa alanlar opsiyonel
- **Status Indicators:** Yeşil/Sarı badge'ler ile durum gösterimi
- **Responsive Design:** Tüm ekran boyutlarına uyumlu

### 📋 Nasıl Kullanılır?

#### İlk Kurulum
1. Uygulamayı başlatın
2. Sağ üstteki "⚙️ Ayarlar" butonuna tıklayın
3. macOS şifrenizi girin
4. "✅ Şifreyi Kaydet ve Koru" butonuna basın
5. Artık her işlemde şifre girmenize gerek yok!

#### Şifre Silme
1. "⚙️ Ayarlar" butonuna tıklayın
2. "🗑️ Kaydedilen Şifreyi Sil" butonuna basın
3. Onaylayın

#### Manuel Şifre Girişi
- Şifre kayıtlı olsa bile, istediğiniz işlemde manuel şifre girebilirsiniz
- Manuel girilen şifre önceliklidir

### 🛠️ Teknik Değişiklikler

#### Backend (app.py)
```python
# Yeni sınıf
class PasswordManager:
    - save_password()      # Şifreyi şifrele ve kaydet
    - get_password()       # Şifreyi çöz ve al
    - delete_password()    # Şifreyi sil
    - has_password()       # Şifre var mı kontrol et
```

#### Yeni API Endpoints
- `GET /api/settings/password` - Şifre durumu kontrolü
- `POST /api/settings/password` - Şifre kaydetme
- `DELETE /api/settings/password` - Şifre silme

#### Frontend (app.js)
```javascript
// Yeni fonksiyonlar
- checkStoredPassword()    // Başlangıçta şifre kontrolü
- openSettings()           # Ayarlar modalını aç
- savePassword()           # Şifreyi kaydet
- deletePassword()         # Şifreyi sil
- updatePasswordUI()       # Şifre alanlarını güncelle
```

### 📦 Yeni Bağımlılıklar

```
cryptography==41.0.7  # Fernet encryption için
```

### 🔄 Geriye Dönük Uyumluluk

- Eski kullanıcılar şifre kaydetmeden devam edebilir
- Manuel şifre girişi hala destekleniyor
- Hiçbir breaking change yok

### 🎯 Gelecek Güncellemeler

- [ ] Şifre değiştirme özelliği
- [ ] Auto-lock (belirli süre sonra şifre silme)
- [ ] Çoklu kullanıcı profilleri
- [ ] Touch ID / Face ID entegrasyonu
- [ ] Backup/restore için şifreleme
- [ ] Activity log

### 📝 Notlar

- Şifreler `~/.uninstaller_config.enc` dosyasında saklanır
- Encryption key `~/.uninstaller_key` dosyasındadır
- Her iki dosya da sadece sizin erişebileceğiniz izinlere sahiptir (600)
- Uygulama silinse bile şifre dosyaları kalır (istediğiniz zaman manuel silebilirsiniz)

---

**Önemli:** Bu güncelleme kullanıcı deneyimini önemli ölçüde iyileştirir. Artık her işlemde şifre yazmak zorunda değilsiniz! 🎉
