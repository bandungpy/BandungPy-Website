from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from starlette.responses import Response

templates = Jinja2Templates(directory="templates")


def not_found_response(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "not_found.html",
        {},
        status_code=404,
    )
