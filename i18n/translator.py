from fluent_compiler.bundle import FluentBundle
from fluentogram.translator_hub import TranslatorHub, FluentTranslator

def create_translator_hub() -> TranslatorHub:
    translator_hub = TranslatorHub(
        {
            "ru": ("ru", "en"),
            "en": ("en", "ru")
        },
        [
        FluentTranslator(
            locale="ru",
            translator=FluentBundle.from_files(
                locale="ru-RU",
                filenames=["i18n/locales/ru/txt.ftl"])),
        FluentTranslator(
            locale="en",
            translator=FluentBundle.from_files(
                locale="en-US",
                filenames=["i18n/locales/en/txt.ftl"])),
        ],
    )
    return translator_hub