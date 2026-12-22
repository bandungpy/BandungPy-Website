from html.parser import HTMLParser

from fastapi.testclient import TestClient

from data.contacts import contacts, telegram_admins
from data.events import events
from main import app

client = TestClient(app)


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._href is not None:
            self.links.append((self._href, " ".join(" ".join(self._text).split())))
            self._href = None
            self._text = []


def test_homepage_renders() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "<title>BandungPy — Bandung Python Community</title>" in response.text
    assert 'id="home"' in response.text
    assert 'id="about"' in response.text
    assert 'id="events"' in response.text
    assert 'id="contact"' in response.text


def test_homepage_shows_three_latest_events() -> None:
    response = client.get("/")

    assert response.status_code == 200
    for event in events[:3]:
        assert event["title"] in response.text
        assert f"/events/{event['id']}" in response.text
        assert f"/static/events/{event['poster_url']}" in response.text
    assert events[3]["title"] not in response.text


def test_contact_links_are_correct() -> None:
    response = client.get("/")
    parser = LinkParser()
    parser.feed(response.text)
    links = dict(parser.links)

    expected_contacts = {}
    for contact in contacts:
        expected_contacts[contact["href"]] = f"{contact['label']} {contact['value']} ↗"
    expected_contacts.update(
        {admin["href"]: admin["label"] for admin in telegram_admins}
    )

    for href, expected_text in expected_contacts.items():
        assert links.get(href) == expected_text
