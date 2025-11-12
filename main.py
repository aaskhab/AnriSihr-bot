import logging
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram_dialog import setup_dialogs
from fluentogram.translator_hub import TranslatorHub

from bot.middlewares.i18n import TranslatorRunnerMiddleware
from i18n.translator import create_translator_hub
from bot.config import load_config
from bot.handling.dialogs.start import start_dialog, handlers
from bot.handling.dialogs.menu import menu_dialog
from bot.handling.dialogs.tests import tests_dialog
from bot.handling.dialogs.library import library_dialog

logger = logging.getLogger(__name__)

async def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(filename)s:%(lineno)d #%(levelname)-8s [%(asctime)s] -%(message)s'
    )

    config = load_config()

    bot = Bot(config.tg_bot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    
    translator_hub: TranslatorHub = create_translator_hub()
    
    dp.include_routers(handlers.user_router)
    dp.include_routers(start_dialog, menu_dialog, tests_dialog, library_dialog)

    dp.update.middleware(TranslatorRunnerMiddleware())
    dp.errors.middleware(TranslatorRunnerMiddleware())

    setup_dialogs(dp)

    await bot.delete_webhook(drop_pending_updates=True)
    dp.workflow_data["_translator_hub"] = translator_hub
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info('Бот выключен')