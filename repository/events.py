from data.events import Events
from data.events import events as event_data


def paginate_events(
    page: int = 1, page_size: int = 10, search: str | None = None
) -> tuple[list[Events], int, int]:
    """Return the events for a page, total pages, and the current page."""
    page_size = max(1, page_size)
    normalized_search = search.strip().casefold() if search else ""

    matching_events = event_data
    if normalized_search:
        matching_events = [
            event
            for event in event_data
            if normalized_search in event["title"].casefold()
            or normalized_search in (event["description"] or "").casefold()
        ]

    total_pages = max(1, (len(matching_events) + page_size - 1) // page_size)
    current_page = min(max(1, page), total_pages)
    start = (current_page - 1) * page_size
    return matching_events[start : start + page_size], total_pages, current_page


def detail_events(id: str) -> Events | None:
    return next((event for event in event_data if event["id"] == id), None)
