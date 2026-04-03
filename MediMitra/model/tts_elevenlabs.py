import os
import requests

ELEVEN_API_KEY = "66f20a19b395bf97be41e80cf1a87bfb1943c898b818d21ed21ed36a45cb2455"
VOICE_ID = "EXAVITQu4vr4xnSDxMaL"
MODEL_ID = "eleven_multilingual_v2"

def generate_tts(text, output_file="reminder.mp3"):
    if not ELEVEN_API_KEY:
        print("❌ ELEVEN_API_KEY not set")
        return None

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": ELEVEN_API_KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg"
    }

    payload = {
        "text": text,
        "model_id": MODEL_ID,
        "voice_settings": {
            "stability": 0.4,
            "similarity_boost": 0.7
        }
    }

    r = requests.post(url, json=payload, headers=headers, timeout=20)

    if r.status_code != 200:
        print("⚠️ ElevenLabs error:", r.status_code, r.text)
        return None

    with open(output_file, "wb") as f:
        f.write(r.content)

    return output_file
