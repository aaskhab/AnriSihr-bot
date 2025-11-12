import logging

from aiogram.types import User, CallbackQuery
from aiogram_dialog import DialogManager, StartMode, ShowMode
from aiogram_dialog.widgets.kbd import Button
from fluentogram import TranslatorRunner

async def main_menu(
        dialog_manager: DialogManager,
        event_from_user: User,
        i18n: TranslatorRunner,
        **kwargs):
        return {"main_menu": i18n.main.menu(), "take_test": i18n.take.test(), "library": i18n.library(),
                "audio": i18n.audio(), "feedback": i18n.feedback(), "profile": i18n.profile()}