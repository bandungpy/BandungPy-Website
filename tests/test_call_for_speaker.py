from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_call_for_speaker_page_renders() -> None:
    response = client.get("/call-for-speaker")

    assert response.status_code == 200
    assert "Bandung.Py" in response.text
    assert "Call for Speakers!" in response.text
    assert "/static/call-for-speaker/Call-for-Speaker.jpg" in response.text
    assert "Lightning Talk ±15 menit" in response.text
    assert "Lightning Talk ± 15 menit" in response.text
    assert "Reguler Talk ± 30 menit" in response.text
    assert "Latihan public speaking" in response.text
    assert "https://bit.ly/bdgpyspeaker" in response.text
    assert "https://t.me/bandungpy" in response.text


def test_navbar_links_to_call_for_speaker() -> None:
    response = client.get("/call-for-speaker")

    assert response.status_code == 200
    assert '<a href="/call-for-speaker">Call for Speaker</a>' in response.text
