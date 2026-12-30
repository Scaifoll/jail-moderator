from aiogram import types, Dispatcher
from aiogram.filters import Command

# 📖 Хендлер команды /help
async def help_command(message: types.Message):
    help_text = (
        "📌 Доступные команды:\n\n"
        "/start — запуск бота\n"
        "/delete — удалить сообщение с кнопкой-ссылкой (нужно ответить этой командой на сообщение)\n"
        "/help — список всех команд\n"
        "/rules — правила беседы\n/report — сообщить о нарушении\n/start_game · /join_game · /cancel_game — морской бой"
    )
    await message.answer(help_text, parse_mode=None)

# 📥 Регистрация хендлера
def register_help_handler(dp: Dispatcher):
    dp.message.register(help_command, Command("help"))
