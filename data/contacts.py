from typing import TypedDict


class Contact(TypedDict):
    label: str
    value: str
    href: str


class TelegramAdmin(TypedDict):
    label: str
    href: str


contacts: list[Contact] = [
    {
        "label": "Instagram",
        "value": "@bandungpy",
        "href": "https://instagram.com/bandungpy",
    },
    {
        "label": "Twitter / X",
        "value": "@bandungpy",
        "href": "https://twitter.com/bandungpy",
    },
    {
        "label": "Facebook",
        "value": "fb.me/bandungpy",
        "href": "https://fb.me/bandungpy",
    },
    {
        "label": "Telegram",
        "value": "t.me/bandung_py",
        "href": "https://t.me/bandung_py",
    },
    {
        "label": "Email",
        "value": "bandungpy@gmail.com",
        "href": "mailto:bandungpy@gmail.com",
    },
    {
        "label": "PythonID",
        "value": "halo@python.or.id",
        "href": "mailto:halo@python.or.id",
    },
]

telegram_admins: list[TelegramAdmin] = [
    {"label": "@BimaAdi419", "href": "https://t.me/BimaAdi419"},
    {"label": "@Ariahadid", "href": "https://t.me/Ariahadid"},
]
