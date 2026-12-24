from datetime import date
from html import unescape

import pytest
from fastapi.testclient import TestClient

from data.events import Events
from main import app
from repository.events import detail_events, paginate_events

client = TestClient(app)


@pytest.fixture
def mock_events(monkeypatch: pytest.MonkeyPatch) -> list[Events]:
    events: list[Events] = [
        {
            "id": "mock-event-1",
            "title": "Mock Event Alpha",
            "poster_url": "mock-event-1.jpg",
            "description": "First mock event",
            "event_date": date(2026, 12, 1),
        },
        {
            "id": "mock-event-2",
            "title": "Mock Event Beta",
            "poster_url": "mock-event-2.jpg",
            "description": "Second mock event",
            "event_date": date(2026, 11, 1),
        },
        {
            "id": "mock-event-3",
            "title": "Mock Event Gamma",
            "poster_url": "mock-event-3.jpg",
            "description": "Third mock event",
            "event_date": date(2026, 10, 1),
        },
        {
            "id": "mock-event-4",
            "title": "Mock Event Delta",
            "poster_url": "mock-event-4.jpg",
            "description": "Fourth mock event",
            "event_date": date(2026, 9, 1),
        },
    ]

    import repository.events as event_repository

    monkeypatch.setattr(event_repository, "event_data", events)
    return events


def test_paginate_events_returns_pages_and_matches_search(
    mock_events: list[Events],
) -> None:
    first_page, total_pages, current_page = paginate_events(page=1, page_size=1)

    assert len(first_page) == 1
    assert total_pages == len(mock_events)
    assert current_page == 1

    matching_events, total_pages, current_page = paginate_events(
        page=1, search="  ALPHA  "
    )
    assert [event["title"] for event in matching_events] == ["Mock Event Alpha"]
    assert (total_pages, current_page) == (1, 1)


def test_detail_events_finds_event_by_id(mock_events: list[Events]) -> None:
    assert detail_events(mock_events[0]["id"]) == mock_events[0]
    assert detail_events("missing-event") is None


def test_events_page_renders_event_cards_and_pagination(
    mock_events: list[Events],
) -> None:
    response = client.get("/events")
    page_html = unescape(response.text)

    assert response.status_code == 200
    assert (
        '<span class="event-heading-our">Our</span> <span>events.</span>' in page_html
    )
    for event in mock_events:
        assert event["title"] in page_html
        assert f"/events/{event['id']}" in page_html
        assert f"/static/events/{event['poster_url']}" in page_html


def test_event_detail_page_renders_event_content(
    mock_events: list[Events],
) -> None:
    event = mock_events[0]
    response = client.get(f"/events/{event['id']}")

    assert response.status_code == 200
    assert event["title"] in response.text
    assert event["poster_url"] in response.text
    assert "Back to home" not in response.text


def test_missing_event_renders_not_found_page() -> None:
    response = client.get("/events/missing-event", follow_redirects=False)

    assert response.status_code == 404
    assert "Back to home" in response.text
