import logging
from aiogram.types import CallbackQuery
from aiogram_dialog import DialogManager, ShowMode, StartMode
from aiogram_dialog.widgets.kbd import Button

from bot.handling.states import TestSG, MenuSG
from bot.utils.tests import test_result

logger = logging.getLogger(__name__)

async def start_sihr_test(callback: CallbackQuery, button: Button, manager: DialogManager):
    manager.dialog_data["yes_answers"] = 0
    manager.dialog_data["test"] = "sihr"
    manager.dialog_data["question"] = 1
    await manager.switch_to(TestSG.questions, show_mode=ShowMode.EDIT)

async def start_evil_eye_test(callback: CallbackQuery, button: Button, manager: DialogManager):
    manager.dialog_data["yes_answers"] = 0
    manager.dialog_data["test"] = "evil-eye"
    manager.dialog_data["question"] = 1
    await manager.switch_to(state=TestSG.questions, show_mode=ShowMode.EDIT)

async def start_ashik_test(callback: CallbackQuery, button: Button, manager: DialogManager):
    manager.dialog_data["yes_answers"] = 0
    manager.dialog_data["test"] = "ashik"
    manager.dialog_data["question"] = 1
    await manager.switch_to(state=TestSG.questions, show_mode=ShowMode.EDIT)

async def start_gin_test(callback: CallbackQuery, button: Button, manager: DialogManager):
    manager.dialog_data["yes_answers"] = 0
    manager.dialog_data["test"] = "gin"
    manager.dialog_data["question"] = 1
    await manager.switch_to(state=TestSG.questions, show_mode=ShowMode.EDIT)


async def yes_answer(callback: CallbackQuery, button: Button, manager: DialogManager):
    question_number = manager.dialog_data.get("question")
    yes_answer = manager.dialog_data.get("yes_answers")
    test = manager.dialog_data.get("test")
    yes_answer += 1
    
    manager.dialog_data["yes_answers"] = yes_answer
    
    result = test_result(question_number, test, yes_answer)

    if result is None:
        question_number += 1
        manager.dialog_data["question"] = question_number
        await manager.switch_to(state=TestSG.questions, show_mode=ShowMode.EDIT)
    else:
        await manager.switch_to(state=TestSG.result, show_mode=ShowMode.EDIT)

async def no_answer(callback: CallbackQuery, button: Button, manager: DialogManager):
    question_number = manager.dialog_data.get("question")
    yes_answers = manager.dialog_data.get("yes_answers")

    test = manager.dialog_data.get("test")
    
    result = test_result(question_number, test, yes_answers)

    if result is None:
        question_number += 1
        manager.dialog_data["question"] = question_number
        await manager.switch_to(state=TestSG.questions, show_mode=ShowMode.EDIT)
    else:
        await manager.switch_to(state=TestSG.result, show_mode=ShowMode.EDIT)
    
    

async def skip_questoin(callback: CallbackQuery, button: Button, manager: DialogManager):
    question_number = manager.dialog_data.get("question")
    yes_answer = manager.dialog_data.get("yes_answers")
    test = manager.dialog_data.get("test")

    result = test_result(question_number, test, yes_answer)

    if result is None:
        question_number += 1
        manager.dialog_data["question"] = question_number
        await manager.switch_to(state=TestSG.questions, show_mode=ShowMode.EDIT)
    else:
        await manager.switch_to(state=TestSG.result, show_mode=ShowMode.EDIT)

async def go_to_library(callback: CallbackQuery, button: Button, manager: DialogManager):
    await manager.start(MenuSG.library, mode=StartMode.RESET_STACK, show_mode=ShowMode.EDIT)

async def back_to_tests(callback: CallbackQuery, button: Button, manager: DialogManager):
    await manager.start(TestSG.choose_test, mode=StartMode.RESET_STACK, show_mode=ShowMode.EDIT)

async def go_to_menu(callback: CallbackQuery, button: Button, manager: DialogManager):
    await manager.start(state=MenuSG.menu, mode=StartMode.RESET_STACK, show_mode=ShowMode.EDIT)