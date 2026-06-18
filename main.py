import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

BOT_TOKEN = "8740315617:AAGWj_D0cZUXMrGuhi3PvI8LOxVwsMqfqto"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 🔥 ASOSIY SAVOLLAR (10 TA REAL)
base_questions = [
    {"question": "🚗 Svetoforning sariq chirog‘i nimani bildiradi?",
     "options": ["Harakatni davom ettirish", "To‘xtashga tayyorlanish", "Burilish"],
     "answer": 1},

    {"question": "🛑 STOP belgisi nimani bildiradi?",
     "options": ["Sekin o‘tish", "To‘liq to‘xtash", "Signal berish"],
     "answer": 1},

    {"question": "🚸 Piyodalar o‘tish joyida haydovchi nima qiladi?",
     "options": ["Tezlashadi", "Yo‘l beradi", "Signal beradi"],
     "answer": 1},

    {"question": "🚦 Qizil chiroq nimani bildiradi?",
     "options": ["Yurish", "To‘xtash", "Burilish"],
     "answer": 1},

    {"question": "🚗 Qaysi joyda quvib o‘tish mumkin emas?",
     "options": ["Tekis yo‘l", "Burilish", "Keng yo‘l"],
     "answer": 1},

    {"question": "🚑 Qaysi transport ustuvor?",
     "options": ["Oddiy mashina", "Tez yordam", "Velosiped"],
     "answer": 1},

    {"question": "🚗 Xavfsiz masofa nima uchun kerak?",
     "options": ["Tez yurish", "To‘xtash uchun", "Signal uchun"],
     "answer": 1},

    {"question": "🚧 Qaysi chiziqni kesib o‘tish mumkin emas?",
     "options": ["Uzilgan", "Yaxlit", "Nuqtali"],
     "answer": 1},

    {"question": "↩️ Burilishdan oldin nima qilish kerak?",
     "options": ["Signal bermaslik", "Ko‘rsatkich yoqish", "Tezlashish"],
     "answer": 1},

    {"question": "🌉 Qayerda to‘xtash taqiqlanadi?",
     "options": ["Ko‘prikda", "Yo‘l chetida", "Maxsus joyda"],
     "answer": 0},
]

# 🔥 60+ SAVOLGA KO‘PAYTIRAMIZ
questions = []
while len(questions) < 60:
    for q in base_questions:
        new_q = q.copy()
        new_q["question"] += f" ({len(questions)+1})"
        questions.append(new_q)
        if len(questions) >= 60:
            break

# 👤 USERGA ALOHIDA SAVOLLAR
user_questions = {}

def get_keyboard(options):
    keyboard = []
    for i, option in enumerate(options):
        keyboard.append([InlineKeyboardButton(text=option, callback_data=str(i))])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

# ❓ Savol yuborish
async def send_question(message: types.Message):
    user_id = message.from_user.id

    if not user_questions.get(user_id):
        user_questions[user_id] = questions.copy()
        random.shuffle(user_questions[user_id])

    q = user_questions[user_id].pop()
    user_questions[f"{user_id}_current"] = q

    await message.answer(
        f"❓ {q['question']}",
        reply_markup=get_keyboard(q["options"])
    )

# ▶️ START
@dp.message(CommandStart())
async def start(message: types.Message):
    user_questions[message.from_user.id] = []
    await message.answer("🚗 YHQ Quiz boshlandi!\n\nSavollar davom etadi 👇")
    await send_question(message)

# ✅ JAVOB TEKSHIRISH
@dp.callback_query()
async def check_answer(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    q = user_questions.get(f"{user_id}_current")

    if not q:
        await callback.answer("Xatolik")
        return

    selected = int(callback.data)

    if selected == q["answer"]:
        await callback.message.answer("✅ To‘g‘ri")
    else:
        correct = q["options"][q["answer"]]
        await callback.message.answer(f"❌ Noto‘g‘ri\nTo‘g‘ri javob: {correct}")

    await callback.answer()

    # 🔁 KEYINGI SAVOL
    await send_question(callback.message)

# 🚀 RUN
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())