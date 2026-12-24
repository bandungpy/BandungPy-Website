from fastapi import APIRouter, Request, Response

from core.jinja_template import templates

router = APIRouter()


@router.get("/call-for-speaker")
async def call_for_speaker_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "call_for_speaker.html",
        {
            "speaker_form_url": "https://bit.ly/bdgpyspeaker",
            "telegram_group_url": "https://t.me/bandungpy",
        },
    )
