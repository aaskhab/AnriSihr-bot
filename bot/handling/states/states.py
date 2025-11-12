from aiogram.fsm.state import State, StatesGroup


class Start(StatesGroup):
    start = State()
    subscription = State()

class MenuSG(StatesGroup):
    menu = State()

class TestSG(StatesGroup):
    choose_test = State()
    questions = State()
    result = State()

class Library(StatesGroup):
    library = State()
    treatment = State()
    olive_oil = State()