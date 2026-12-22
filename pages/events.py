from fastapi import APIRouter, Query, Request, Response

from core.jinja_template import not_found_response, templates
from repository.events import detail_events, paginate_events

router = APIRouter()


@router.get("/events")
async def events_page(
    request: Request,
    page: int = Query(default=1, ge=1),
    search: str | None = None,
) -> Response:
    event_list, total_pages, current_page = paginate_events(page=page, search=search)
    return templates.TemplateResponse(
        request,
        "events.html",
        {
            "events": event_list,
            "total_pages": total_pages,
            "current_page": current_page,
            "search": search or "",
        },
    )


@router.get("/events/{id}")
async def event_detail(request: Request, id: str) -> Response:
    event = detail_events(id)
    if event is None:
        return not_found_response(request)
    return templates.TemplateResponse(
        request,
        "event_detail.html",
        {"event": event},
    )
