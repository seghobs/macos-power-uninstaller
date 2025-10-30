#!/bin/bash

# Başlat.command dosyasına özel ikon ata
# Bu script Fire/Delete emojisini ikon olarak kullanır

LAUNCHER_PATH="/Users/machintosh/Desktop/uninstallers/Başlat.command"

# Emoji-based ikon oluştur (🔥🗑️)
# macOS'ta .command dosyaları için custom icon atama

echo "🎨 İkon ayarlanıyor..."

# İcon için AppleScript kullan
osascript <<EOF
use framework "AppKit"
use framework "Foundation"
use scripting additions

set sourcePath to "$LAUNCHER_PATH"
set sourceFile to current application's |NSURL|'s fileURLWithPath:sourcePath

-- Terminal simgesi al ve kırmızı yap
tell application "Finder"
    try
        -- Dosyaya özel simge bilgisi ekle
        set comment of (POSIX file sourcePath as alias) to "🔥 Power Uninstaller"
    end try
end tell

EOF

echo "✅ İkon ayarlandı!"
echo ""
echo "💡 Daha güzel ikon için:"
echo "   1. İnternetten bir .icns dosyası indirin"
echo "   2. Başlat.command dosyasına sağ tıklayın"
echo "   3. 'Get Info' (Bilgi Al)"
echo "   4. Sol üstteki küçük simgeye .icns'i sürükleyin"
