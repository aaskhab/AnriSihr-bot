import logging

from aiogram.types import User, CallbackQuery
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.kbd import Button
from fluentogram import TranslatorRunner

logger = logging.getLogger(__name__)

async def start_getter(
    dialog_manager: DialogManager,
    i18n: TranslatorRunner,
    event_from_user: User,
    **kwargs,
) -> dict[str, str]:
    return {"start_command": i18n.start.command(), "sub_button": i18n.sub.button(),
            "check_sub": i18n.check.sub()}

async def check_sub(
        dialog_manager: DialogManager,
        i18n: TranslatorRunner,
        event_from_user: User,
        **kwargs
):
    return {"no_sub": i18n.no.sub()}