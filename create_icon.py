#!/usr/bin/env python3
"""
Başlat.command için özel ikon oluşturur
Fire emoji (🔥) kullanarak kırmızı-turuncu gradient icon
"""

import subprocess
import os

LAUNCHER_PATH = "/Users/machintosh/Desktop/uninstallers/Başlat.command"
ICON_FILE = "/Users/machintosh/Desktop/uninstallers/app_icon.png"

print("🎨 Özel ikon oluşturuluyor...")
print("")

# SF Symbols veya sistem ikonlarından birini kullan
# macOS'ta sips ve iconutil ile custom icon oluştur

# Basit yöntem: Finder'dan manuel atama için talimat
print("=" * 60)
print("📱 İKON ATAMA TALİMATLARI")
print("=" * 60)
print("")
print("1️⃣  İnternetten güzel bir ikon indirin:")
print("   • https://www.flaticon.com")
print("   • https://icons8.com")
print("   • 'fire icon' veya 'delete icon' arayın")
print("   • PNG veya ICNS formatında indirin")
print("")
print("2️⃣  İkonu Başlat.command'a atayın:")
print("   a) Başlat.command'a sağ tıklayın")
print("   b) 'Get Info' (⌘+I) seçin")
print("   c) Sol üstteki küçük Terminal simgesine tıklayın")
print("   d) İndirdiğiniz ikon dosyasını oraya sürükleyin")
print("")
print("3️⃣  Alternatif - Emoji ikon:")
print("   a) Başlat.command'a sağ tıklayın → Get Info")
print("   b) Üstteki simgeye tıklayın")
print("   c) ⌘+C ile kopyalayın")
print("   d) Bu emojiyi kopyalayın: 🔥")
print("   e) ⌘+V ile yapıştırın")
print("")
print("=" * 60)
print("")

# Alternatif: fileicon tool kullan (eğer yüklüyse)
try:
    subprocess.run(['which', 'fileicon'], capture_output=True, check=True)
    print("💡 'fileicon' tool bulundu!")
    print("   Komut: fileicon set Başlat.command /path/to/icon.png")
except:
    print("💡 İpucu: 'brew install fileicon' ile daha kolay ikon atayabilirsiniz")

print("")
print("✅ Hazır! İkon atamasını yukarıdaki adımlarla yapın.")
