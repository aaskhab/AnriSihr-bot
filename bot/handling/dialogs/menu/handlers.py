from aiogram_dialog import DialogManager, StartMode, ShowMode
from aiogram.types import CallbackQuery
from aiogram_dialog.widgets.kbd import Button

from bot.handling.states import TestSG


async def go_choose_test(
        callback: CallbackQuery,
        button: Button,
        dialog_manager: DialogManager,
):
    await dialog_manager.start(state=TestSG.choose_test, mode=StartMode.RESET_STACK, show_mode=ShowMode.EDIT)