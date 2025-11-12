from aiogram_dialog import DialogManager
from fluentogram import TranslatorRunner

async def library_getter(
        dialog_manager: DialogManager,
        i18n: TranslatorRunner,
        **kwargs
):
    return {"library_menu": i18n.library.menu(), "azkars": i18n.azkars(),
                "treatmenting": i18n.treatmenting(), "ill": i18n.ill(), "main_menu": i18n.main.menu()}

async def treatment_getter(
        dialog_manager: DialogManager,
        i18n: TranslatorRunner,
        **kwargs
):
    return {"treatment_menu": i18n.treatment.menu(), "olive_oil": i18n.olive.oil.treatment(),
            "water_swim": i18n.water.swim.treatment(), "water_drink": i18n.water.drink.treatment(),
            "back_to_library": i18n.back.library()}

async def olive_oil_getter(
        dialog_manager: DialogManager,
        i18n: TranslatorRunner,
        **kwargs,
):
    current_page = dialog_manager.dialog_data["page"]
    olive_oil_key = f"olive-oil-section-{current_page}"
    return {"olive_oil_section": i18n.get(olive_oil_key), "next": i18n.next(), "back": i18n.back(),
                "olive_oil_page": i18n.olive.oil.page(current=current_page), "page": current_page,
                "back_to_treatment": i18n.back.treatment()}