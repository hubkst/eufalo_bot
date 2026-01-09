from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📅 Учебная неделя")],
        [KeyboardButton(text="📚 База глаголов"), KeyboardButton(text="🎯 Доп. тренировки")],
        [KeyboardButton(text="📘 Грамматика")],
        [KeyboardButton(text="📝 Контрольная работа")]
    ],
    resize_keyboard=True
)
