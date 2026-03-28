import asyncio
import datetime
import pytz
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
import os

api_id = 32151128
api_hash = '670de937cb5319c413246dd3a1e4c367'
mystring = '1ApWapzMBu3f5yYiwAWts_j_7MtSuYTWAo5QLdsAEQN_kahD2sgXyCovFsitH03nZRZ0ZZAcC1vV9DNVVSsjsjEfwL-EZRdp96VmeUq8zgaE940EcvuP9Tt6YYwQIvinl4x-t9s3WNzKUu-DX47HcN_ijND967qNk9wIpn1-GkPNkUSl_BbTX20zBNMIyidmWjxkwCW7ayzvn7syZzen_LjlIoaBq1-tK1shKSMR24hi6_UJW7LMh5OrLp7Kd3yvLkt2BqN8y-CgPznA7_v_3wxLy7vHDljOowT3PfXrRtuYXtZB2sQc_fWwbZPm5oeYWfMTjIyl707V_ScqgovzgMcPZi2Aidvg='

async def main():
    client = TelegramClient(StringSession(mystring), api_id, api_hash)
    await client.start()
    tashkent_tz = pytz.timezone('Asia/Tashkent')
    
    print("Soat ishga tushdi va Render 'uyqusi'ga qarshi himoya qo'shildi.")
    
    while True:
        try:
            vqt = datetime.datetime.now(tashkent_tz).strftime("%H:%M")
            yangi_bio = f"{vqt} 🕒 | Время — деньги 💵"
            await client(functions.account.UpdateProfileRequest(about=yangi_bio))
            
            # Har 45 soniyada yangilaydi (Render o'chib qolmasligi uchun)
            await asyncio.sleep(45) 
        except Exception as e:
            print(f"Xato: {e}")
            await asyncio.sleep(20)

if __name__ == "__main__":
    asyncio.run(main())
