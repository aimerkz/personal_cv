import gettext
from pathlib import Path

LOCALE_DIR = Path(__file__).parent / "locale"

_translation: gettext.NullTranslations = gettext.NullTranslations()


def load(lang_code: str) -> None:
    global _translation
    _translation = gettext.translation(
        domain="messages",
        localedir=str(LOCALE_DIR),
        languages=[lang_code],
        fallback=True,
    )


def _(message: str) -> str:
    return _translation.gettext(message)
