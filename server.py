from fastapi import FastAPI, Request
import requests
import uvicorn

app = FastAPI()

# ================= SOZLAMALAR =================
BOT_TOKEN = "8912577771:AAEuHhV_CwA7RUGlU3N7vH1-h63qNIziKUQ"
CHANNEL_ID = "@TRAD1NG_571"
# ==============================================

def send_telegram(text: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Telegram yuborishda xatolik: {e}")

@app.post("/webhook")
async def webhook(request: Request):
    try:
        data = await request.json()
        action = data.get("action", "")
        tf = str(data.get("tf", "")).upper()
        
        # 1. YANGI SIGNAL (NEW_ZONE)
        if action == "NEW_ZONE":
            z_type = data.get("type", "BUY")
            e_top = data.get("entryTop", "")
            e_bot = data.get("entryBottom", "")
            sl = data.get("sl", "")
            emoji = "🟢" if z_type == "BUY" else "🔴"
            
            text = (
                f"🔥 <b>SIGNAL</b>\n"
                f"━━━━━━━━━━━━━━━━━━\n"
                f"📊 <b>Juftlik:</b> XAUUSD ({tf})\n"
                f"🧭 <b>Yo'nalish:</b> {emoji} <b>{z_type} LIMIT</b>\n"
                f"📥 <b>Kirish:</b> <code>{e_bot} - {e_top}</code>\n"
                f"🛑 <b>SL:</b> <code>{sl}</code>\n"
                f"🎯 <b>TP 1:</b> <code>70 pips (Save) ✅</code>\n"
                f"🚀 <b>TP 2:</b> <code>Open</code>\n"
                f"⏳ <b>Status:</b> Limit ter\n"
                f"━━━━━━━━━━━━━━━━━━\n"
                f"🧠 <i>Nafsga qarab ishla UKA</i>"
            )
            send_telegram(text)

        # 2. ZONAGA 50 PIPS QOLGANDA (APPROACHING)
        elif action == "APPROACHING":
            text = (
                f"⏳ <b>OGOHLANTIRISH</b>\n"
                f"━━━━━━━━━━━━━━━━━━\n"
                f"📊 <b>Juftlik:</b> XAUUSD ({tf})\n"
                f"⚠️ <b>Status:</b> Narx zonaga 50 pips yaqinlashdi!\n"
                f"👀 <i>Limitlaringizni tekshirib oling.</i>\n"
                f"━━━━━━━━━━━━━━━━━━\n"
                f"🧠 <i>Nafsga qarab ishla UKA</i>"
            )
            send_telegram(text)

        # 3. HARAKAT VA NATIJA (UPDATE)
        elif action == "UPDATE":
            status = data.get("status", "")
            move = data.get("move", "0")
            
            if "Worked" in status:
                text = (
                    f"🚀 <b>RUNNING UPDATE</b>\n"
                    f"━━━━━━━━━━━━━━━━━━\n"
                    f"📊 <b>Juftlik:</b> XAUUSD ({tf})\n"
                    f"🔥 <b>Foyda:</b> <code>+{move} pips</code>\n"
                    f"🎯 <b>TP 1:</b> <code>70 pips (Save) ✅</code>\n"
                    f"🎯 <b>TP 2:</b> <code>Open</code>\n"
                    f"✅ <b>Status:</b> {status}\n"
                    f"━━━━━━━━━━━━━━━━━━\n"
                    f"💰 <i>Foydani qisman fiksatsiya qilib, bezubitakka o'ting!</i>\n"
                    f"🧠 <i>Nafsga qarab ishla UKA</i>"
                )
            else:
                text = (
                    f"❌ <b>FAILED UPDATE</b>\n"
                    f"━━━━━━━━━━━━━━━━━━\n"
                    f"📊 <b>Juftlik:</b> XAUUSD ({tf})\n"
                    f"🛑 <b>Status:</b> {status}\n"
                    f"📉 <i>Zona sham tanasi bilan yorib o'tildi.</i>\n"
                    f"━━━━━━━━━━━━━━━━━━\n"
                    f"🧠 <i>Nafsga qarab ishla UKA</i>"
                )
            send_telegram(text)

        return {"status": "success"}

    except Exception as e:
        print("Xatolik:", e)
        return {"status": "error", "detail": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)