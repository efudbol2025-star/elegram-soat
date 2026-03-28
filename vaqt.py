import asyncio
import datetime
from telethon import TelegramClient, functions

# Sizning ma'lumotlaringiz
api_id = 32151128
api_hash = '670de937cb5319c413246dd3a1e4c367'

async def main():
    # Yangi sessiya nomi bilan ulanamiz
    client = TelegramClient('yangi_vaqt_sessiyasi', api_id, api_hash)
    await client.start()
    print("Muvaffaqiyatli ulandi! Soat ishga tushdi.")
    
    while True:
        try:
            # Hozirgi vaqtni olish
            vqt = datetime.datetime.now().strftime("%H:%M")
            
            # Bio matni
            yangi_bio = f"{vqt} 🕒 | Время — деньги 💵"
            
            # Profilni yangilash
            await client(functions.account.UpdateProfileRequest(about=yangi_bio))
            
            # 60 soniya kutish
            await asyncio.sleep(60)
        except Exception as e:
            print(f"Xato yuz berdi: {e}")
            await asyncio.sleep(10)

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(main())