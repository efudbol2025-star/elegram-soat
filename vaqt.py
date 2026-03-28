import asyncio
import datetime
from telethon import TelegramClient, functions
from telethon.sessions import StringSession

# Sizning ma'lumotlaringiz
api_id = 32151128
api_hash = '670de937cb5319c413246dd3a1e4c367'

# Siz olgan o'sha uzun kod kankretna shu yerda bo'lishi kerak:
mystring = '1ApWapzMBu3f5yYiwAWts_j_7MtSuYTWAo5QLdsAEQN_kahD2sgXyCovFsitH03nZRZ0ZZAcC1vV9DNVVSsjsjEfwL-EZRdp96VmeUq8zgaE940EcvuP9Tt6YYwQIvinl4x-t9s3WNzKUu-DX47HcN_ijND967qNk9wIpn1-GkPNkUSl_BbTX20zBNMIyidmWjxkwCW7ayzvn7syZzen_LjlIoaBq1-tK1shKSMR24hi6_UJW7LMh5OrLp7Kd3yvLkt2BqN8y-CgPznA7_v_3wxLy7vHDljOowT3PfXrRtuYXtZB2sQc_fWwbZPm5oeYWfMTjIyl707V_ScqgovzgMcPZi2Aidvg='

async def main():
    # StringSession orqali ulanish
    client = TelegramClient(StringSession(mystring), api_id, api_hash)
    await client.start()
    print("Muvaffaqiyatli ulandi! Soat Render serverida ishlashni boshladi.")
    
    while True:
        try:
            # Toshkent vaqti (Server vaqti bilan farq qilishi mumkin, keyinroq to'g'irlaymiz)
            vqt = datetime.datetime.now().strftime("%H:%M")
            yangi_bio = f"{vqt} 🕒 | Время — деньги 💵"
            
            # Profil bio-sini yangilash
            await client(functions.account.UpdateProfileRequest(about=yangi_bio))
            
            # 60 soniya kutish
            await asyncio.sleep(60)
        except Exception as e:
            print(f"Xato yuz berdi: {e}")
            await asyncio.sleep(10)

if __name__ == "__main__":
    asyncio.run(main())+-
