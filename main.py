from fastapi import FastAPI, Request, Response
from fastapi.staticfiles import StaticFiles

from core.jinja_template import not_found_response, templates
from data.contacts import contacts, telegram_admins
from pages.call_for_speaker import router as call_for_speaker_router
from pages.events import router as events_router
from repository.events import paginate_events

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(events_router)
app.include_router(call_for_speaker_router)


@app.get("/")
async def homepage(request: Request) -> Response:
    latest_events, _, _ = paginate_events(page=1, page_size=3)
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "contacts": contacts,
            "telegram_admins": telegram_admins,
            "events": latest_events,
        },
    )


@app.get("/{path:path}", include_in_schema=False)
async def unknown_path(request: Request, path: str) -> Response:
    return not_found_response(request)
