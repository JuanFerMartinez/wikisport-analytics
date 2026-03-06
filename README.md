# WikiSport Analytics MVP

## Project overview
`wikisport-analytics` is a local-first MVP for first-party web analytics in WikiSport. It captures browser events with a lightweight tracker, receives them in a FastAPI backend, stores them temporarily in memory, and exposes basic metrics for a simple dashboard.

## MVP scope
This MVP includes:
- Event ingestion endpoint (`POST /events`)
- In-memory event storage (no database yet)
- Core metrics endpoints (`/metrics/summary`, `/metrics/pages`, `/metrics/events`)
- Advanced metrics endpoints:
  - `/metrics/referrers`
  - `/metrics/devices`
  - `/metrics/utm`
  - `/metrics/scroll`
  - `/metrics/top-clicks`
  - `/metrics/sponsors`
  - `/metrics/sessions`
- Vanilla JavaScript tracker (`tracker.js`)
- Vanilla dashboard (`dashboard/`)
- Local test page to trigger events (`test_page/`)

## Folder structure
```text
wikisport-analytics/
  backend/
    app/
      __init__.py
      main.py
      config.py
      database.py
      models.py
      schemas.py
      storage.py
      services/
        __init__.py
        event_service.py
        metrics_service.py
      routes/
        __init__.py
        events.py
        metrics.py
      utils/
        __init__.py
        helpers.py
    requirements.txt
    .env.example
  tracker/
    tracker.js
  dashboard/
    index.html
    styles.css
    app.js
  test_page/
    index.html
  requests/
    test_events.http
  README.md
```

## Installation and setup
1. Open the project folder in VS Code.
2. Move into the backend folder:
   ```bash
   cd wikisport-analytics/backend
   ```

## Create and activate virtual environment
### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Install dependencies
```bash
pip install -r requirements.txt
```

## Run FastAPI
From `wikisport-analytics/backend`:
```bash
uvicorn app.main:app --reload
```

API base URL:
- `http://127.0.0.1:8000`

## Test with the local test page
1. Start a local static server in the project root (`wikisport-analytics`) or use VS Code Live Server.
2. Open `test_page/index.html` from your local server (recommended URL: `http://127.0.0.1:5501/test_page/index.html`).
3. Interact with link, sponsor link, button, scroll, and newsletter form.
4. Tracker sends events to `http://127.0.0.1:8000/events`.

## Open the dashboard
1. Serve `dashboard/index.html` with the same local server.
2. Open `http://127.0.0.1:5500/dashboard/index.html` (or port `5501`).
3. Dashboard refreshes every 5 seconds and reads:
   - `GET /metrics/summary`
   - `GET /metrics/pages`
   - `GET /metrics/events`
   - `GET /metrics/referrers`
   - `GET /metrics/devices`
   - `GET /metrics/utm`
   - `GET /metrics/scroll`
   - `GET /metrics/top-clicks`
   - `GET /metrics/sponsors`
   - `GET /metrics/sessions`

## Use REST Client file
Install VS Code extension **REST Client** and open:
- `requests/test_events.http`

Run requests in order:
1. `GET /`
2. `POST /events`
3. `GET /metrics/summary`
4. `GET /metrics/pages`
5. `GET /metrics/events`
6. `GET /metrics/referrers`
7. `GET /metrics/devices`
8. `GET /metrics/utm`
9. `GET /metrics/scroll`
10. `GET /metrics/top-clicks`
11. `GET /metrics/sponsors`
12. `GET /metrics/sessions`

## Current limitations
- Data is stored only in memory.
- Restarting the backend clears all events.
- No authentication or tenant isolation.
- No persistent queue or retry system.
- No advanced visualization or segmentation.

## Next steps for PostgreSQL integration
1. Add SQLAlchemy models in `app/models.py`.
2. Implement DB engine/session setup in `app/database.py`.
3. Add repository layer to switch between in-memory and PostgreSQL storage.
4. Create migrations with Alembic.
5. Update metrics queries to run in SQL for scalability.

## Next steps for production deployment (`api.wikisportco.com`)
1. Deploy backend on a cloud VM or managed platform.
2. Configure `api.wikisportco.com` DNS to point to backend.
3. Put Nginx/Traefik in front of Uvicorn/Gunicorn.
4. Enable HTTPS certificates (Let's Encrypt or managed certs).
5. Restrict CORS to trusted domains and monitor traffic.
6. Add PostgreSQL and persistent logging/monitoring.
