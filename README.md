# Pragyan AI Assistant

Ek lightweight PWA AI Assistant jisme **"Hey Pragyan"** Wake Word (Voice Activation), Hindi/English voice input & output, aur **Cloudflare Worker Proxy** support shamil hai (taaki users ko API key na dalni pade).

## Files
- `index.html` — Main web app UI + `"Hey Pragyan"` Wake Word + Offline fallback
- `cloudflare-worker.js` — Cloudflare Worker proxy code (`GEMINI_API_KEY` secret ke saath)
- `manifest.json` — PWA app manifest
- `sw.js` — Service worker (offline caching ke liye)
- `icon.svg` — Pragyan AI app icon

## Setup
1. **GitHub Pages:** Sabhi files ko apni GitHub repository ke root folder mein upload karein.
2. **Bina API Key ke chalane ke liye:**
   - Cloudflare Workers mein ek naya Worker banayein aur `cloudflare-worker.js` ka code paste karein.
   - Worker ki **Settings > Variables and Secrets** mein `GEMINI_API_KEY` ko Secret ke roop mein save karein.
   - Pragyan AI kholkar ⚙️ **Settings** mein apna Worker URL paste kar dein (ya `index.html` mein `DEFAULT_WORKER_URL` mein daal dein).
3. **"Hey Pragyan" chalane ke liye:**
   - App kholne ke baad upar **🎙️ Hey Pragyan** button par tap karein aur mic permission Allow kar dein.
