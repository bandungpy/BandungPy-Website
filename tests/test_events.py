from html import unescape

from fastapi.testclient import TestClient

from data.events import events
from main import app
from repository.events import detail_events, paginate_events

client = TestClient(app)


def test_paginate_events_returns_pages_and_matches_search() -> None:
    first_page, total_pages, current_page = paginate_events(page=1, page_size=1)

    assert len(first_page) == 1
    assert total_pages == len(events)
    assert current_page == 1

    matching_events, total_pages, current_page = paginate_events(
        page=1, search="  OKTOBER  "
    )
    assert [event["title"] for event in matching_events] == [
        "Meetup BandungPy Oktober 2026"
    ]
    assert (total_pages, current_page) == (1, 1)


def test_detail_events_finds_event_by_id() -> None:
    assert detail_events(events[0]["id"]) == events[0]
    assert detail_events("missing-event") is None


def test_events_page_renders_event_cards_and_pagination() -> None:
    response = client.get("/events")
    page_html = unescape(response.text)

    assert response.status_code == 200
    assert (
        '<span class="event-heading-our">Our</span> <span>events.</span>' in page_html
    )
    for event in events:
        assert event["title"] in page_html
        assert f"/events/{event['id']}" in page_html
        assert f"/static/events/{event['poster_url']}" in page_html


def test_event_detail_page_renders_event_content() -> None:
    event = events[0]
    response = client.get(f"/events/{event['id']}")

    assert response.status_code == 200
    assert event["title"] in response.text
    assert event["poster_url"] in response.text
    assert "Back to home" not in response.text


def test_missing_event_renders_not_found_page() -> None:
    response = client.get("/events/missing-event", follow_redirects=False)

    assert response.status_code == 404
    assert "Back to home" in response.text


def test_unknown_path_renders_not_found_page() -> None:
    response = client.get("/a/path-that-does-not-exist")

    assert response.status_code == 404
    assert "Back to home" in response.text
