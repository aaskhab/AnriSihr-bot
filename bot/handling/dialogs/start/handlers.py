from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog import DialogManager, StartMode, ShowMode
from fluentogram import TranslatorRunner

from bot.handling.states import Start, MenuSG

user_router = Router()

@user_router.message(CommandStart())
async def start_command(message: Message, dialog_manager: DialogManager, i18n: TranslatorRunner):
    user_id = message.from_user.id
    member = await message.bot.get_chat_member(chat_id="@antisihrrr", user_id=user_id)

    if member.status in ("member", "creator", "administrator"):
        await dialog_manager.start(state=MenuSG.menu, show_mode=ShowMode.SEND)
    else:
        await dialog_manager.start(Start.start, mode=StartMode.RESET_STACK)

async def check_subscription(
        callback: CallbackQuery,
        button: Button,
        manager: DialogManager):
    i18n: TranslatorRunner = manager.middleware_data["i18n"]
    
    user_id = callback.from_user.id
    member = await callback.bot.get_chat_member(chat_id="@antisihrrr", user_id=user_id)
    
    if member.status in ("member", "creator", "administrator"):
        await manager.start(state=MenuSG.menu, show_mode=ShowMode.EDIT)
    else:
        await callback.answer(text=i18n.no.sub())