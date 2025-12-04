import asyncio
from datetime import datetime
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.error import TelegramError

BOT_TOKEN = "8060552903:AAF3Uolwo3bgz_0gbRhmuXFjLQQot_8Ttxg"
GROUP_ID = -1002457023914
INTERVAL_MINUTES = 5

MESSAGE_TEXT = """🧑‍🎓 عايز تذاكر صح؟ ZaKeR-ai - مدرس ذكاء اصطناعي معاك طول الوقت

✔️ اسأل أي سؤال وهتوصلك الاجابة فثواني بالتفصيل
✔️ لخص أي محاضرة وهتلاقي كمان ملخصات جاهزة فكل المواد
✔️ امتحانات بنفس اسلوب امتحانات الوزارة للتدريب

💰 الأسعار:
🆓 مجاني → 5 أسئلة/يوم
📚 أدبي → 149 ج.م/شهر
📖 أدبي بلس → 299 ج.م/شهر (∞ + صور)
🔬 علمي → 249 ج.م/شهر
🧪 علمي بلس → 399 ج.م/شهر (∞ + صور)

🎁 جرب ببلاش دلوقتي ⬇️⬇️
https://zaker-ai.com/"""

last_message_id = None

async def delete_old_message(bot):
    global last_message_id
    if last_message_id is None:
        return
    try:
        await bot.delete_message(chat_id=GROUP_ID, message_id=last_message_id)
        print(f"تم مسح الرسالة رقم {last_message_id}")
    except TelegramError as e:
        print(f"مقدرتش امسح الرسالة: {e}")
    last_message_id = None

async def send_promo_message(bot):
    global last_message_id
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton(text="📱 انضم لجروب التيليجرام", url="https://t.me/zakeraiplatformchat")]
    ])
    try:
        msg = await bot.send_message(chat_id=GROUP_ID, text=MESSAGE_TEXT, reply_markup=keyboard)
        last_message_id = msg.message_id
        print(f"تم إرسال رسالة جديدة برقم {msg.message_id}")
    except TelegramError as e:
        print(f"فشل إرسال الرسالة: {e}")

async def run():
    bot = Bot(token=BOT_TOKEN)
    print("البوت شغال...")
    while True:
        print(f"--- {datetime.now().strftime('%H:%M:%S')} ---")
        await delete_old_message(bot)
        await asyncio.sleep(2)
        await send_promo_message(bot)
        await asyncio.sleep(INTERVAL_MINUTES * 60)

if __name__ == "__main__":
    asyncio.run(run())
