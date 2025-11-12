import logging
from aiogram_dialog import DialogManager
from fluentogram import TranslatorRunner

from bot.utils.tests import test_result

logger = logging.getLogger(__name__)

async def choose_test(
    dialog_manager: DialogManager,
    i18n: TranslatorRunner,
    **kwargs,
):
    return {"choose_test": i18n.choose.test(), "sihr": i18n.sihr.test(), "evil_eye": i18n.evil.eye.test(),
            "ashik": i18n.ashik.test(), "gin": i18n.gin.test(), "main_menu": i18n.main.menu()}

async def get_question(
    dialog_manager: DialogManager,
    i18n: TranslatorRunner,
    **kwargs,
):
    test = dialog_manager.dialog_data.get("test")
    question_number = dialog_manager.dialog_data.get("question")
    logger.info("current_test: %s", test)
    logger.info("number of question: %s", question_number)
    
    key = f"{test}-{question_number}"
    logger.info("key: %s", key)

    return {"question": i18n.get(key), "yes_answer": i18n.yes.answer(), "no_answer": i18n.no.answer(),
            "skip_answer": i18n.skip.answer(), "back_to_tests": i18n.back.to.tests(),
            "main_menu": i18n.main.menu()}

async def get_test_result(
    dialog_manager: DialogManager,
    i18n: TranslatorRunner,
    **kwargs,
):
    test = dialog_manager.dialog_data.get("test")
    question_n = dialog_manager.dialog_data.get("question")
    yes_answers = dialog_manager.dialog_data.get("yes_answers")
    
    result = test_result(question_n, test, yes_answers)

    if result:
        return {"result": i18n.get(f"{test}-positive"), "main_menu": i18n.main.menu(),
                "treatment": i18n.treatment()}
    else:
        return {"result": i18n.get(f'{test}-negative'), "main_menu": i18n.main.menu(),
                "treatment": i18n.treatment()}