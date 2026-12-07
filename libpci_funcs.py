"""مولّد تلقائياً — مكتبة libpci لـ APL.

مكتبة libpci للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libpci، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBPCI_FUNCS = {
    "ليبسي_غلاف_علم_بروبيرتي": "libpci.wrapper.flag_property",
    "ليبسي_غلاف_ليب_PCI": "libpci.wrapper.LibPCI",
    "ليبسي_غلاف_ليب_PCI_أغلق": "libpci.wrapper.LibPCI.close",
    "ليبسي_غلاف_ليب_PCI_لوكوب_ديفيك_اسم": "libpci.wrapper.LibPCI.lookup_device_name",
    "ليبسي_غلاف_ليب_PCI_لوكوب_سوبسيستيم_ديفيك_اسم": "libpci.wrapper.LibPCI.lookup_subsystem_device_name",
    "ليبسي_غلاف_ليب_PCI_لوكوب_فيندور_اسم": "libpci.wrapper.LibPCI.lookup_vendor_name",
}

LIBPCI_CONSTS = {
}

IMPORT_MODULES = ['libpci', 'libpci.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:libpci)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBPCI_HELP = [
    "# libpci - مكتبة libpci للغة APL",
]

_LIBPCI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libpci_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBPCI_CONSTS:
        return LIBPCI_CONSTS[word]
    if word in LIBPCI_FUNCS:
        return LIBPCI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBPCI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBPCI_TOKEN.sub(_libpci_replace, text)
