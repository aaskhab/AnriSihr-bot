from aiogram_dialog import Dialog, Window, DialogManager
from aiogram_dialog.widgets.kbd import Group, Button, Row
from aiogram_dialog.widgets.text import Format, Const

from .getters import choose_test, get_question, get_test_result
from bot.handling.states import TestSG
from bot.handling.dialogs.tests.handlers import (start_sihr_test, go_to_menu, start_ashik_test,
    start_gin_test, start_evil_eye_test, yes_answer, back_to_tests, no_answer, skip_questoin,
    go_to_library)


tests_window = Window(
    Format("{choose_test}"),
    Group(
        Button(Format("{sihr}"), id="sihr", on_click=start_sihr_test),
        Button(Format("{evil_eye}"), id="evil_eye", on_click=start_evil_eye_test),
        Button(Format("{gin}"), id="gin", on_click=start_gin_test),
        Button(Format("{ashik}"), id="ashik", on_click=start_ashik_test),
        width=2
    ),
    Button(Format("{main_menu}"), id="main_menu", on_click=go_to_menu),
    getter=choose_test,
    state=TestSG.choose_test,
)

sihr_test_window = Window(
    Format("{question}"),
    Group(
        Button(Format("{yes_answer}"), id="yes", on_click=yes_answer),
        Button(Format("{no_answer}"), id="no", on_click=no_answer),
        Button(Format("{skip_answer}"), id="skip", on_click=skip_questoin),
        width=2
    ),
    Button(Format("{back_to_tests}"), id="back_to_tests", on_click=back_to_tests),
    state=TestSG.questions,
    getter=get_question,
)

result_window = Window(
    Format("{result}"),
    Button(Format("{treatment}"), id="library", on_click=go_to_library),
    Button(Format("{main_menu}"), id="main_menu", on_click=go_to_menu),
    state=TestSG.result,
    getter=get_test_result,
)

tests_dialog = Dialog(
    tests_window,
    sihr_test_window,
    result_window
)