#!/data/data/com.termux/files/usr/bin/bash
set -e
echo "🔧 Pragyan AI Termux Setup शुरू हो रहा है..."
pkg update -y && pkg upgrade -y
pkg install -y python termux-api
echo "✅ सेटअप पूरा!"
echo "👉 ध्यान दें: Play Store/F-Droid से 'Termux:API' ऐप भी इंस्टॉल करें।"
echo "▶️ चलाने के लिए लिखें: python termux_bridge/pragyan_termux.py"
