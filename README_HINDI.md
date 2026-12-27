# Pragyan AI (प्रज्ञान AI) — तुम्हारा पर्सनल Android AI असिस्टेंट

इस ZIP पैकेज में तुम्हारे अपने पर्सनल AI असिस्टेंट का पूरा सेटअप है — खुद का **लोगो**, खुद का **नाम**, हिंदी/इंग्लिश **वॉइस कमांड**, और **Android लॉक-स्क्रीन असिस्टेंट** सपोर्ट के साथ।

## फोल्डर में क्या-क्या है?
- `assets/` — तुम्हारा कस्टम AI लोगो (`logo.svg`, `logo_512.png`, `logo_192.png`)
- `web_app/` — मोबाइल में सीधे चलने वाला **PWA असिस्टेंट** (वॉइस इनपुट, बोलकर जवाब, गणित, समय/तारीख, Wikipedia, और वैकल्पिक Gemini API Key)
- `termux_bridge/` — Android फोन में **Termux** पर चलने वाला Python असिस्टेंट (`pragyan_termux.py`) — टॉर्च, बैटरी, कॉल, YouTube, WhatsApp और `सिखाओ: सवाल = जवाब` मेमोरी के साथ
- `android_app/` — असली **Native Android Kotlin प्रोजेक्ट** जो सिस्टम का **Default Digital Assistant** बनकर **लॉक स्क्रीन** पर भी पावर बटन/जेस्चर से खुल सकता है
- `config.json` — नाम, भाषा और कस्टम कमांड बदलने के लिए एक आसान फ़ाइल

## इस्तेमाल करने के 3 आसान तरीके

### 1. तुरंत फोन पर चलाओ (Web App / PWA)
1. `web_app/` फोल्डर की फाइलें अपने फोन में या GitHub Pages पर अपलोड करके `index.html` खोलो।
2. Chrome मेनू (⋮) → **Add to Home Screen** दबाओ — अब लोगो के साथ यह तुम्हारे फोन पर ऐप जैसा दिखेगा।
3. **सेटिंग्स (⚙️)** में जाकर अपना नाम बदल सकते हो और चाहो तो अपनी Gemini API Key सिर्फ़ अपने फोन के ब्राउज़र में सेव कर सकते हो। (API Key कभी सार्वजनिक GitHub पर अपलोड मत करना!)

### 2. Termux से फोन के असली काम करवाओ
1. फोन में **Termux** और **Termux:API** ऐप इंस्टॉल करो।
2. ZIP अनज़िप करके टर्मिनल में चलाओ:
   ```bash
   bash termux_bridge/install_termux.sh
   python termux_bridge/pragyan_termux.py
   ```
3. अब `v` दबाकर बोलो: *"टॉर्च जलाओ"*, *"बैटरी कितनी है"*, *"YouTube खोलो"*, *"समय क्या हुआ है"*।

### 3. असली लॉक-स्क्रीन AI असिस्टेंट बनाओ (Android APK)
1. `android_app/` फोल्डर को **Android Studio** (या GitHub Actions Android Build) में खोलकर **APK** बनाओ और फोन में इंस्टॉल करो।
2. फोन की **Settings → Apps → Default apps → Digital assistant app** में जाकर **Pragyan AI** चुनो।
3. इसमें `showWhenLocked="true"`, `turnScreenOn="true"`, और `VoiceInteractionService` पहले से सेट है — इसलिए अब यह पावर बटन या असिस्टेंट जेस्चर से **लॉक स्क्रीन** पर भी काम करेगा।
