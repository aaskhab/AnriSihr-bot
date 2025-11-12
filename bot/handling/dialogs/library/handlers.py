from aiogram_dialog import DialogManager, ShowMode
from aiogram_dialog.widgets.kbd import Button
from aiogram.types import CallbackQuery

from bot.handling.states.states import Library


async def go_to_library(
        callback: CallbackQuery,
        button: Button,
        manager: DialogManager,
):
    await manager.start(state=Library.library, show_mode=ShowMode.EDIT)

async def go_to_treatment(
        callback: CallbackQuery,
        button: Button,
        manager: DialogManager,
):
    await manager.next(show_mode=ShowMode.EDIT)

async def back_to_library(
        callback: CallbackQuery,
        button: Button,
        manager: DialogManager,
):
    await manager.back(show_mode=ShowMode.EDIT)

async def go_to_olive_oil(
        callback: CallbackQuery, 
        button: Button,
        manager: DialogManager,
):
    manager.dialog_data["page"] = 1
    await manager.next(show_mode=ShowMode.EDIT)

async def back_to_olive_oil(
        callback: CallbackQuery,
        button: Button,
        manager: DialogManager,
):
    await manager.back(show_mode=ShowMode.EDIT)

async def next_page(callback: CallbackQuery, button: Button, manager: DialogManager):
    page = manager.dialog_data["page"]
    page += 1
    manager.dialog_data["page"] = page

async def back_page(callback: CallbackQuery, button: Button, manager: DialogManager):
    page = manager.dialog_data["page"]

    if page == 1:
        await callback.answer("Вы находитесь на первой странице")
    else:
        page -= 1
        manager.dialog_data["page"] = page

async def go_to_first(callback: CallbackQuery, button: Button, manager: DialogManager):
    manager.dialog_data["page"] = 1