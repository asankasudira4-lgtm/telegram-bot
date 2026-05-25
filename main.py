from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    LabeledPrice,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from aiogram.utils.deep_linking import create_start_link
import asyncio

# =========================
# BOT TOKEN
# =========================

TOKEN = 8756282959: AAFEqPf fK4bwVdECXkI8c1TzRc-
NotniJAo

bot = Bot(token=TOKEN)
dp = Dispatcher()

# =========================
# VIDEO FILE IDs
# =========================

VIDEOS = {
    "pack1": [
        "FILE_ID_1",
        "FILE_ID_2",
        "FILE_ID_3"
    ]
}

# =========================
# START COMMAND
# =========================

@dp.message(CommandStart(deep_link=True))
async def start_with_pack(message: Message, command):

    pack = command.args

    if pack == "pack1":

        prices = [
            LabeledPrice(
                label="Unlock Premium Pack",
                amount=1000
            )
        ]

        await bot.send_invoice(
            chat_id=message.chat.id,
            title="🎬 Premium Video Pack",
            description="Unlock all premium videos",
            payload="pack1",
            provider_token="",
            currency="XTR",
            prices=prices
        )

# =========================
# NORMAL START
# =========================

@dp.message(CommandStart())
async def normal_start(message: Message):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⭐ Unlock Pack",
                    url="https://t.me/taptoearnlkbot"
                )
            ]
        ]
    )

    await message.answer(
        "🎬 Welcome To Premium Videos\n\nClick Unlock Below",
        reply_markup=keyboard
    )

# =========================
# PRE CHECKOUT
# =========================

@dp.pre_checkout_query()
async def pre_checkout(pre_checkout_query):

    await bot.answer_pre_checkout_query(
        pre_checkout_query.id,
        ok=True
    )

# =========================
# PAYMENT SUCCESS
# =========================

@dp.message(F.successful_payment)
async def successful_payment(message: Message):

    await message.answer(
        "✅ Payment Successful!\n\nSending Videos..."
    )

    for video_id in VIDEOS["pack1"]:

        await bot.send_video(
            chat_id=message.chat.id,
            video=video_id
        )

# =========================
# FILE ID GETTER
# =========================

@dp.message(F.video)
async def get_file_id(message: Message):

    await message.answer(
        f"FILE ID:\n\n{message.video.file_id}"
    )

# =========================
# MAIN
# =========================

async def main():

    await dp.start_polling(bot)

asyncio.run(main())
