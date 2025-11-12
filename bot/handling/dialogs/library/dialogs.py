from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.text import Format, Const
from aiogram_dialog.widgets.kbd import Row, Group, Button

from bot.handling.states.states import Library
from bot.handling.dialogs.tests.handlers import go_to_menu
from bot.handling.dialogs.library.handlers import back_page, go_to_treatment, back_to_library, go_to_olive_oil, next_page
from bot.handling.dialogs.library.handlers import go_to_first, back_to_olive_oil
from .getters import library_getter, treatment_getter, olive_oil_getter


library_window = Window(
    Format("{library_menu}"),
    Group(
        Row(
            Button(Format("{treatmenting}"), id="treatmenting", on_click=go_to_treatment),
            Button(Format("{azkars}"), id="azkars"),
            Button(Format("{ill}"), id="ill")
        ),
        width=2,
    ),
    Button(Format("{main_menu}"), id="main_menu", on_click=go_to_menu),
    getter=library_getter,
    state=Library.library
)

treatment_window = Window(
    Format("{treatment_menu}"),
    Group(
        Row(
            Button(Format("{olive_oil}"), id="olive_oil", on_click=go_to_olive_oil),
            Button(Format("{water_swim}"), id="water_swim"),
            Button(Format("{water_drink}"), id="water_drink")
        ),
        width=2
    ),
    Button(Format("{back_to_library}"), id="back_to_library", on_click=back_to_library),
    getter=treatment_getter,
    state=Library.treatment,
)

olive_oil_treatment = Window(
    Format("{olive_oil_section}"),
    Group(
        Row(
            Button(Format("{back}"), id="back_page", on_click=back_page),
            Button(Format("{olive_oil_page}"), id="go_to_first", on_click=go_to_first),
            Button(Format("{next}"), id="next_page", on_click=next_page),
        ),
        width=3,
    ),
    Button(Format("{back_to_treatment}"), id="back_treatment", on_click=back_to_olive_oil),
    getter=olive_oil_getter,
    state=Library.olive_oil,
)

library_dialog = Dialog( 
    library_window,
    treatment_window,
    olive_oil_treatment,
)