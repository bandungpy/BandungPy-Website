# BandungPy Website
BandungPy community website. Stack: fastapi + htmx.

## Requirements
- python 3.14
- uv 0.14

## Installation
- install depedencies `uv sync`
- run app `uv run fastapi dev`
- open on browser [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Static Analysis and Testing
make sure the code pass all of this
- `uv run ruff format` (code formating)
- `uv run ruff check` (linting)
- `uv run pyrefly check` (typechecking)
- `uv run pytest . -n auto` (testing,
add/update the testing if you add/update api or pages)

## Project Structure
- core/ (code that shared and used by all modules)
- data/ (contains "dynamic" data to show on pages)
- pages/ (routes that serving html page, it structure by it prefix)
  - events.py (all pages with prefix /events)
  - call_for_speaker.py (all pages with prefix /call-for-speaker)
  - ...
- repository/ (CRUD function to read data, it named based on it's data)
  - events.py (CRUD related to events)
  - contacts.py (CRUD related to contacts)
  - ...
- skills/ (LLM reusable skill)
- static/ (CSS, JS and Image)
  - styles/ (all css file. It named based on html file who using it except styles.css)
    - styles.css (global style)
    - index.css (css style for index.html)
    - events.css (css style for events.html)
    - ...
- templates/ (html file, all html file named after the page it served, every html file can only used styles.css and {paged_name}.css in order to reduce css collision)
  - index.html (page /)
  - events.html (page /events)
  - event_detail.html (page /events/{id})
  - ...
  - layout/ (contain reusable layout)
  - partials/ (reusable component, also include htmx html response)
- tests/ (testing. testing named based on it's page (test_{page_name}.py))
- main.py (server entry point)

## Design System
see [Design System](./skills/design-standard.md)

