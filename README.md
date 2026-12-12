# Duke vs GT Game Summary

A Django app that shows a summary of a game and the events that happened in it.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ to add games and events.

## Layout

- `config/` – project settings and root URLs
- `games/` – the app: `Game` and `GameEvent` models, views, URLs, templates
- `games/templates/games/` – HTML templates

Run tests with `python manage.py test`.
