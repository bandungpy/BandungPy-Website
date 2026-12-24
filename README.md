# BandungPy Website
BandungPy community website. Stack: fastapi + htmx.

## Requirements
- python 3.14
- uv 0.14

## Installation
- install depedencies `uv sync`
- run app `uv run fastapi dev`
- open on port browser [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Static Analysis and Testing
- `uv run ruff format` (code formating)
- `uv run ruff check` (linting)
- `uv run pyrefly check` (typechecking)
- `uv run pytest . -n auto` (testing)

