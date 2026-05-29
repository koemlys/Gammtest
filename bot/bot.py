"""
Telegram Bot - Game Launcher
ផ្ញើប៊ូតុងបើក Mini App ឲ្យ User
"""

import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)
from dotenv import load_dotenv

# ════════════════════════════════════════════
# Load Configuration
# ════════════════════════════════════════════
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
MINIAPP_URL = os.getenv("MINIAPP_URL")

if not BOT_TOKEN:
    raise RuntimeError("❌ BOT_TOKEN មិនមាន! សូមដាក់ក្នុង .env file")
if not MINIAPP_URL:
    raise RuntimeError("❌ MINIAPP_URL មិនមាន! សូមដាក់ក្នុង .env file")

# ════════════════════════════════════════════
# Logging Setup
# ════════════════════════════════════════════
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

# ════════════════════════════════════════════
# Initialize Bot & Dispatcher
# ════════════════════════════════════════════
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)
dp = Dispatcher()


# ════════════════════════════════════════════
# Keyboard Builder
# ════════════════════════════════════════════
def main_keyboard() -> InlineKeyboardMarkup:
    """បង្កើតប៊ូតុងបើក Mini App"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎮 Open Game",
                    web_app=WebAppInfo(url=MINIAPP_URL),
                )
            ]
        ]
    )


# ════════════════════════════════════════════
# Command Handlers
# ════════════════════════════════════════════
@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """ដោះស្រាយ /start command"""
    user_name = message.from_user.first_name or "Player"

    welcome_text = (
        f"👋 សួស្តី <b>{user_name}</b>!\n\n"
        "🎮 ស្វាគមន៍មកកាន់ហ្គេមរបស់យើង!\n\n"
        "👇 ចុចប៊ូតុងខាងក្រោម ដើម្បីចាប់ផ្តើមលេងភ្លាមៗ\n"
        "✅ លេងបានក្នុង Telegram\n"
        "✅ មិនបាច់ចេញទៅ Browser ខាងក្រៅ"
    )

    await message.answer(
        text=welcome_text,
        reply_markup=main_keyboard(),
    )
    logger.info(f"User {message.from_user.id} ({user_name}) started the bot")


@dp.message(F.text == "/help")
async def cmd_help(message: Message) -> None:
    """ដោះស្រាយ /help command"""
    help_text = (
        "ℹ️ <b>របៀបប្រើប្រាស់</b>\n\n"
        "/start - ចាប់ផ្តើម Bot\n"
        "/help - ជំនួយ\n\n"
        "ចុចប៊ូតុង 🎮 Open Game ដើម្បីចាប់ផ្តើមលេង"
    )
    await message.answer(help_text, reply_markup=main_keyboard())


@dp.message(F.text)
async def fallback(message: Message) -> None:
    """ដោះស្រាយសារផ្សេងៗ"""
    await message.answer(
        "🎮 ចុចប៊ូតុងខាងក្រោម ដើម្បីលេងហ្គេម 👇",
        reply_markup=main_keyboard(),
    )


# ════════════════════════════════════════════
# Main Entry Point
# ════════════════════════════════════════════
async def main() -> None:
    """ចាប់ផ្តើម Bot"""
    logger.info("🚀 Starting Telegram Bot...")
    logger.info(f"📱 Mini App URL: {MINIAPP_URL}")

    # លុប Webhook ចាស់ (បើមាន)
    await bot.delete_webhook(drop_pending_updates=True)

    # ចាប់ផ្តើម Polling
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        logger.info("👋 Bot stopped")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("⛔ Bot stopped by user")
