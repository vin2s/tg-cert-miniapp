import asyncio
import logging
import os
from urllib.parse import urlencode

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    MenuButtonWebApp,
    Message,
    WebAppInfo,
)
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://vin2s.github.io/tg-cert-miniapp/")
CERT_CODE = os.getenv("CERT_CODE", "").strip()

if not BOT_TOKEN:
    raise RuntimeError("Укажи BOT_TOKEN в файле .env или в переменных окружения")

dp = Dispatcher()


def build_url(code: str | None = None) -> str:
    final_code = (code or CERT_CODE).strip()
    if not final_code:
        return WEBAPP_URL
    sep = "&" if "?" in WEBAPP_URL else "?"
    return f"{WEBAPP_URL}{sep}{urlencode({'code': final_code})}"


@dp.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject) -> None:
    url = build_url(command.args)
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎁 Открыть подарок",
                    web_app=WebAppInfo(url=url),
                )
            ]
        ]
    )
    await message.answer(
        "🎄 <b>С Новым годом, Доченька!</b>\n\n"
        "Тебе пришёл подарочный сертификат OZON ✨\n"
        "Нажми на кнопку ниже, чтобы открыть сюрприз!",
        parse_mode="HTML",
        reply_markup=kb,
    )


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=BOT_TOKEN)

    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="🎁 Подарок",
            web_app=WebAppInfo(url=build_url()),
        )
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
