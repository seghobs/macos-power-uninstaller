#!/bin/bash

# macOS Power Uninstaller Launcher
# Çift tıklama ile çalıştırılır

# Script'in bulunduğu dizine geç
cd "$(dirname "$0")"

echo "╔════════════════════════════════════════════════════════════╗"
echo "║         🔥 MACOS POWER UNINSTALLER BAŞLATILIYOR          ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Python3'ün yüklü olup olmadığını kontrol et
if ! command -v python3 &> /dev/null; then
    echo "❌ HATA: Python3 yüklü değil!"
    echo "Python3'ü yüklemek için: brew install python3"
    read -p "Devam etmek için Enter'a basın..."
    exit 1
fi

# Flask'ın yüklü olup olmadığını kontrol et
if ! python3 -c "import flask" &> /dev/null; then
    echo "📦 Flask yükleniyor..."
    pip3 install Flask
    if [ $? -ne 0 ]; then
        echo "❌ Flask yüklenemedi!"
        read -p "Devam etmek için Enter'a basın..."
        exit 1
    fi
fi

echo "✅ Python3 hazır"
echo ""

# Virtual environment kontrol et ve oluştur
VENV_DIR="venv"

if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Sanal ortam oluşturuluyor..."
    python3 -m venv "$VENV_DIR"
    if [ $? -ne 0 ]; then
        echo "❌ Sanal ortam oluşturulamadı!"
        read -p "Devam etmek için Enter'a basın..."
        exit 1
    fi
    echo "✅ Sanal ortam oluşturuldu"
else
    echo "✅ Sanal ortam mevcut"
fi

echo ""

# Sanal ortamı aktifleştir
source "$VENV_DIR/bin/activate"

echo "📚 Kütüphaneler kontrol ediliyor..."
echo ""

# Flask kontrol et ve yükle
if ! python -c "import flask" 2>/dev/null; then
    echo "📦 Flask yüklenemiyor..."
    pip install --upgrade pip -q
    pip install -r requirements.txt -q
    if [ $? -ne 0 ]; then
        echo "❌ Flask yüklenemedi!"
        read -p "Devam etmek için Enter'a basın..."
        exit 1
    fi
    echo "✅ Flask yüklendi"
else
    echo "✅ Flask hazır"
fi

echo ""
echo "✅ Tüm kütüphaneler hazır!"
echo ""
echo "⚠️  UYARI: Bu uygulama güçlü izinler gerektirir!"
echo "⚠️  İşlem sırasında admin şifreniz istenecek"
echo ""
echo "🚀 Uygulama başlatılıyor..."
echo ""

# Flask uygulamasını başlat
python app.py

# Uygulama kapandığında - Terminal'ı kapat
echo ""
echo "👋 Uygulama kapatıldı - Terminal kapanıyor..."
sleep 0.3

# Terminal'ı tamamen kapat
killall Terminal 2>/dev/null

exit 0
