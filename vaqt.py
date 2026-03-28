import asyncio
import datetime
import pytz
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

# Bu qism Render-ni aldash uchun (sayt kabi ko'rinadi)
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Soat ishlab turibdi!")

def run_server():
    server_address = ('0.0.0.0', 10000)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    httpd.serve_forever()

# --- Telegram qismi ---
api_id = 32151128
api_hash = '670de937cb5319c413246dd3a1e4c367'
mystring = '1ApWapzMBu3f5yYiwAWts_j_7MtSuYTWAo5QLdsAEQN_kahD2sgXyCovFsitH03nZRZ0ZZAcC1vV9DNVVSsjsjEfwL-EZRdp96VmeUq8zgaE940EcvuP9Tt6YYwQIvinl4x-t9s3WNzKUu-DX47HcN_ijND967qNk9wIpn1-GkPNkUSl_BbTX20zBNMIyidmWjxkwCW7ayzvn7syZzen_LjlIoaBq1-tK1shKSMR24hi6_UJW7LMh5OrLp7Kd3yvLkt2BqN8y-CgPznA7_v_3wxLy7vHDljOowT3PfXrRtuYXtZB2sQc_fWwbZPm5oeYWfMTjIyl707V_ScqgovzgMcPZi2Aidvg='

async def clock_loop():
    client = TelegramClient(StringSession(mystring), api_id, api_hash)
    await client.start()
    tashkent_tz = pytz.timezone('Asia/Tashkent')
    
    while True:
        try:
            vqt = datetime.datetime.now(tashkent_tz).strftime("%H:%M")
            yangi_bio = f"{vqt} 🕒 | Время — деньги 💵"
            await client(functions.account.UpdateProfileRequest(about=yangi_bio))
            await asyncio.sleep(45)
        except Exception as e:
            await asyncio.sleep(10)

if __name__ == "__main__":
    # Serverni alohida oqimda ishga tushiramiz
    threading.Thread(target=run_server, daemon=True).start()
    # Soatni ishga tushiramiz
    asyncio.run(clock_loop())
