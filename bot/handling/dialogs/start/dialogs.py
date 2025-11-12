from aiogram_dialog import Dialog, Window, DialogManager
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.kbd import Url, Button, Column

from .handlers import check_subscription
from .getters import start_getter
from ...states import Start

start_window = Window(
    Format("{start_command}"),
    Column(
        Url(Format("{sub_button}"), Const("https://t.me/antisihrrr")),
        Button(Format("{check_sub}"), id="check_sub", on_click=check_subscription),
    ),
    state=Start.start,
    getter=start_getter,
)

start_dialog = Dialog(
    start_window,
)