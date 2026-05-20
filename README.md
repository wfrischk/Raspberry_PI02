# Projekt02 Template

Funktionierendes Python-Template mit pyenv und Poetry.

## Struktur
- src/: Quellcode
- tests/: Tests
- pyproject.toml: Projekt- und Tool-Konfiguration
- .python-version: Gewuenschte Python-Version fuer pyenv

## Setup mit pyenv und Poetry
1. Python installieren (falls noch nicht vorhanden):
	 pyenv install 3.13.5
2. Im Projektordner aktivieren:
	 pyenv local 3.13.5
3. Abhaengigkeiten installieren:
	 poetry install

## Ausfuehren
- App starten:
	poetry run projekt02
- Alternativ:
	poetry run python -m projekt02.main

## Entwickeln
- Tests:
	poetry run pytest
- Lint:
	poetry run ruff check .

## Hinweis
poetry run alleine ist kein gueltiger Befehl. Es muss immer ein Kommando dahinter stehen, z. B. poetry run pytest.
