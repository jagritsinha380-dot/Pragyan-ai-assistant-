#!/usr/bin/env python3
"""Pragyan AI — Termux Android Assistant Bridge.
Runs natively on Android via Termux + Termux:API.
"""
import datetime
import json
import os
import re
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE / "config.json"
MEMORY_PATH = Path(__file__).resolve().parent / "learned_memory.json"


def load_json(path: Path, default):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return default


def save_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def run_cmd(cmd: list[str]) -> str:
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return r.stdout.strip()
    except Exception:
        return ""


def speak(text: str, enabled: bool = True) -> None:
    print(f"\n🤖 {text}")
    if enabled:
        subprocess.run(["termux-tts-speak", "-l", "hi", text], check=False)


def listen() -> str:
    out = run_cmd(["termux-speech-to-text"])
    return out.strip()


def wiki_summary(query: str) -> str | None:
    clean = re.sub(r"(क्या है|कौन है|के बारे में बताओ|who is|what is|wikipedia)", "", query, flags=re.I).strip()
    if not clean:
        return None
    lang = "hi" if re.search(r"[\u0900-\u097F]", clean) else "en"
    url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(clean)}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PragyanAI/1.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("extract")
    except Exception:
        return None


def safe_math(text: str):
    cleaned = re.sub(r"[^0-9+\-*/().% ]", "", text).strip()
    if not cleaned or not re.search(r"[+\-*/%]", cleaned):
        return None
    try:
        return eval(cleaned, {"__builtins__": {}}, {})
    except Exception:
        return None


def handle_query(query: str, cfg: dict, memory: dict) -> str:
    q = query.strip()
    low = q.lower()
    name = cfg.get("assistant_name_hindi", "प्रज्ञान AI")

    if q.startswith("सिखाओ:") or low.startswith("teach:"):
        body = q.split(":", 1)[1]
        if "=" in body:
            k, v = body.split("=", 1)
            memory[k.strip().lower()] = v.strip()
            save_json(MEMORY_PATH, memory)
            return f"याद रख लिया! '{k.strip()}' का जवाब '{v.strip()}' सेव हो गया।"

    if low in memory:
        return memory[low]
    if low in cfg.get("custom_commands", {}):
        return cfg["custom_commands"][low]

    if any(w in low for w in ["समय", "time", "kitne baje", "बजे"]):
        return "अभी समय हुआ है " + datetime.datetime.now().strftime("%I:%M %p")
    if any(w in low for w in ["तारीख", "date", "आज"]):
        return "आज की तारीख है " + datetime.datetime.now().strftime("%d %B %Y")

    # Torch / Flashlight
    if any(w in low for w in ["torch on", "flashlight on", "टॉर्च जलाओ", "लाइट जलाओ"]):
        run_cmd(["termux-torch", "on"])
        return "टॉर्च चालू कर दी है।"
    if any(w in low for w in ["torch off", "flashlight off", "टॉर्च बंद", "लाइट बंद"]):
        run_cmd(["termux-torch", "off"])
        return "टॉर्च बंद कर दी है।"

    # Battery
    if any(w in low for w in ["battery", "बैटरी"]):
        raw = run_cmd(["termux-battery-status"])
        if raw:
            try:
                info = json.loads(raw)
                return f"बैटरी {info.get('percentage')}% है ({info.get('status')})."
            except Exception:
                pass
        return "बैटरी जानकारी के लिए Termux:API ऐप इंस्टॉल करें।"

    # Call
    m_call = re.search(r"(?:call|कॉल|फोन लगाओ)\s*(\+?\d{10,13})", q, flags=re.I)
    if m_call:
        num = m_call.group(1)
        run_cmd(["termux-telephony-call", num])
        return f"{num} पर कॉल लगा रहा हूँ।"

    # Open URL / YouTube
    if "youtube" in low or "यूट्यूब" in low:
        run_cmd(["termux-open-url", "https://m.youtube.com"])
        return "YouTube खोल रहा हूँ।"
    if "whatsapp" in low or "व्हाट्सएप" in low:
        run_cmd(["termux-open-url", "https://wa.me/"])
        return "WhatsApp खोल रहा हूँ।"

    # Math
    calc = safe_math(q)
    if calc is not None:
        return f"जवाब है {calc}"

    # Identity
    if any(w in low for w in ["tum kaun", "who are you", "तुम कौन हो", "तुम्हारा नाम"]):
        return f"मैं {name} हूँ, तुम्हारा पर्सनल Android असिस्टेंट।"

    # Wikipedia fallback
    wiki = wiki_summary(q)
    if wiki:
        return wiki[:450]

    return "यह कमांड अभी लोकल मोड में नहीं है। 'सिखाओ: सवाल = जवाब' लिखकर मुझे नया जवाब सिखा सकते हो।"


def main():
    cfg = load_json(CONFIG_PATH, {})
    memory = load_json(MEMORY_PATH, {})
    voice = bool(cfg.get("voice_reply_enabled", True))
    name = cfg.get("assistant_name_hindi", "प्रज्ञान AI")

    print("=" * 46)
    print(f"  ✨ {name} — Termux Android Assistant")
    print("  Commands: 'v' बोलकर पूछो | 'exit' बाहर निकलो")
    print("=" * 46)
    run_cmd(["termux-wake-lock"])
    speak(f"नमस्ते! मैं {name} हूँ। बताओ क्या काम करना है?", voice)

    try:
        while True:
            user_input = input("\nतुम > ").strip()
            if user_input.lower() in {"exit", "quit", "बंद करो"}:
                speak("ठीक है, फिर मिलते हैं!", voice)
                break
            if user_input.lower() == "v":
                print("🎤 सुन रहा हूँ...")
                user_input = listen()
                print(f"सुना गया: {user_input}")
            if not user_input:
                continue
            reply = handle_query(user_input, cfg, memory)
            speak(reply, voice)
    finally:
        run_cmd(["termux-wake-unlock"])


if __name__ == "__main__":
    main()
