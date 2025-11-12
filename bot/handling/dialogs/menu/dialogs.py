from aiogram_dialog.widgets.text import Format, Const
from aiogram_dialog.widgets.kbd import Row, Group, Button, Url
from aiogram_dialog import Dialog, Window, DialogManager

from bot.handling.states.states import MenuSG

from .getters import main_menu
from bot.handling.dialogs.menu.handlers import go_choose_test
from bot.handling.dialogs.library.handlers import go_to_library

menu_window = Window(
    Format("{main_menu}"),
    Button(
        Format("{take_test}"), id="take_test", on_click=go_choose_test),
    Group(
        Row(
            Button(Format("{library}"), id="library", on_click=go_to_library),
            Button(Format("{audio}"), id="audio"),
            Url(Format("{feedback}"), id="feedback", url=Const("t.me/kularinskiy"))
        ),
        width=2
    ),
    state=MenuSG.menu,
    getter=main_menu,
)

menu_dialog = Dialog(
    menu_window,
)