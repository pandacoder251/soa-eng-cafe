# Project Requirements — SOA English Café

This document specifies the functional, non-functional, technical, environment, and deployment requirements for the **SOA English Café** full-stack web application.

> **Note on Python dependencies:** Pip dependencies live in [`backend/requirements.txt`](backend/requirements.txt). Do **not** add a `requirements.txt` at the repository root, as commit `42546df` intentionally removed it so Vercel builds only the frontend.

---

## 1. Project Overview & Scope

SOA English Café is a responsive, content-managed web platform showcasing the club's identity, leadership and core team, founders, events, podcasts, student achievements (Spotlight), and published newsletters.

- **Frontend:** Single-page React application (built with Vite, deployed to Vercel).
- **Backend:** Read-only public REST API and Django Admin CMS (deployed to Render with Gunicorn).
- **Database:** PostgreSQL (required; SQLite URLs are rejected by `backend/config/settings.py`).
- **Media Storage:** Local disk (`backend/media/` / Render persistent disk) or Supabase S3-compatible object storage (`USE_SUPABASE_STORAGE=true`).
- **External Integrations:** Substack subscription embed and YouTube oEmbed / playlist metadata lookup for podcast thumbnails.

---

## 2. System Prerequisites

| Requirement | Version / Specification                                                                         |
| ----------- | ----------------------------------------------------------------------------------------------- |
| Node.js     | `20.19+` or `22.12+` (required by Vite 8)                                                       |
| npm         | Bundled with Node.js (uses `npm ci` with `frontend/package-lock.json`)                          |
| Python      | `3.12+` (required by `Django==6.1.4`; `asgiref==3.14.0` requires `3.11+`)                       |
| PostgreSQL  | `16+` for local development (or Docker `postgres:16-alpine`) / managed PostgreSQL in production |
| Git         | Any modern version                                                                              |
| Browser     | Modern evergreen browser (Chrome, Firefox, Safari, Edge) with JavaScript and PDF iframe support |

---

## 3. Technology Stack & Dependencies

### Frontend (`frontend/package.json`)

| Package                                                                  | Version   | Purpose                                           |
| ------------------------------------------------------------------------ | --------- | ------------------------------------------------- |
| `react` / `react-dom`                                                    | `^19.3.1` | UI rendering                                      |
| `lucide-react`                                                           | `^1.90.0` | Icon library                                      |
| `vite`                                                                   | `^8.4.0`  | Dev server and production bundler (devDependency) |
| `@vitejs/devtools`, `@vitejs/devtools-rolldown`, `@vitejs/devtools-vite` | `^0.8.3`  | Vite dev tooling (devDependencies)                |

### Backend (`backend/requirements.txt`)

| Package                             | Constraint                           | Purpose                                          |
| ----------------------------------- | ------------------------------------ | ------------------------------------------------ |
| `Django`                            | `==6.1.4`                            | Web framework & Admin CMS                        |
| `djangorestframework`               | `==3.18.3`                           | Public read-only REST API & throttling           |
| `django-cors-headers`               | `==4.9.0`                            | CORS policy enforcement                          |
| `dj-database-url`                   | `==3.2.0`                            | PostgreSQL connection parsing via `DATABASE_URL` |
| `psycopg[binary]`                   | `>=3.2,<4`                           | PostgreSQL driver                                |
| `python-dotenv`                     | `>=1.0,<2`                           | Loading `.env` in local development              |
| `pillow`                            | `==13.0.0`                           | Image field handling & thumbnail support         |
| `PyMuPDF`                           | `==2.3`                              | Newsletter PDF thumbnail generation              |
| `django-storages`                   | `==1.14.6`                           | S3-compatible storage backend                    |
| `boto3` / `botocore` / `s3transfer` | `==1.45.9` / `==1.45.9` / `==0.19.5` | Supabase S3 API client                           |
| `gunicorn`                          | `>=23,<24`                           | Production WSGI server                           |
| `whitenoise`                        | `>=6.8,<7`                           | Compressed static file serving                   |
| `asgiref` / `sqlparse`              | `==3.14.0` / `==0.6.1`               | Django core dependencies                         |

---

## 4. Functional Requirements

| ID        | Feature                        | Requirement                                                                                                                                                                                                                                                                                      |
| --------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **FR-1**  | Public Pages & Routing         | Support client-side routes `/` (Home: Hero, About, Newsletter Carousel, Substack & footer), `/core` (Core Team), `/events` (Events & Podcasts), `/newsletter` (Newsletter Archive & PDF Reader), `/spotlight` (Achievements), and `/founder` (Founders).                                         |
| **FR-2**  | Dynamic Theming                | Support light and dark themes toggled via the Header, persisted in `localStorage` under `soa-theme`, and applied via `document.body.dataset.theme` with theme-specific hero media (`light_theme_hero.mp4` / `dark_theme_hero.mp4`).                                                              |
| **FR-3**  | Django Admin CMS               | Authorized admins must be able to create, edit, reorder, activate/deactivate, and publish/unpublish Newsletters, Founders, Core Members, Events, Podcasts, and Spotlights via `/admin/` without rebuilding the frontend.                                                                         |
| **FR-4**  | Published/Active Filtering     | Public API endpoints must expose only records where `is_published=True` (Newsletters, Events, Spotlights) or `is_active=True` (Founders, Core Members, Podcasts).                                                                                                                                |
| **FR-5**  | Newsletter Reader & Thumbnails | Validate uploaded newsletter files as `.pdf`. Auto-generate cover thumbnails from the PDF via `PyMuPDF` when missing or when a PDF is replaced. Omit raw `pdf_url` from API responses and serve PDFs only via `/api/newsletters/<id>/read/`, rendering pages to canvases with printing and browser-native PDF controls disabled. |
| **FR-6**  | Grouped Team Directory         | Provide `/api/team/` grouping active Core Members into `secretariat` (Secretariat), `tech` (Tech Team), and `content team` (Core Member, sorted case-insensitively by name).                                                                                                                     |
| **FR-7**  | Podcasts                       | Serve active YouTube playlist entries with optional server-side thumbnail resolution via YouTube oEmbed and `og:image` fallback.                                                                                                                                                                 |
| **FR-8**  | Seasonal Effects               | Determine the current season on the backend (`backend/content/season.py`: Dec–Feb `winter`, Mar–May `spring`, Jun–Aug `summer`, Sep–Nov `autumn`), expose it via `/api/seasonal/` and `/api/site-content/`, and render effects in `SeasonalLayer.jsx` (currently `Autumn.jsx` and `Winter.jsx`). |
| **FR-9**  | Live Content Polling           | Frontend hooks (`useApiCollection`, `useApiObject` in `frontend/src/utils/api.js`) must poll API endpoints every 30 seconds by default and abort superseded requests on unmount or refresh.                                                                                                      |
| **FR-10** | Substack Integration           | Embed the Substack subscription widget configured by `SUBSTACK_USERNAME` in `frontend/src/utils/substackConfig.js` (`https://soaenglishcafe.substack.com/embed`).                                                                                                                                |
| **FR-11** | Backend Health Endpoint        | `GET /` on the backend returns JSON confirming service status and linking to `/api/` and `/admin/`.                                                                                                                                                                                              |

---

## 5. Data Model Requirements (`backend/content/models.py`)

| Model        | Key Fields                                                                                                                                                                                                           | Ordering                                 |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| `CoreMember` | `name`, `role`, `category` (`secretariat` / `tech` / `content team`), `quote`, `photo` (`profiles/`), `session`, `order`, `is_active`, timestamps                                                                    | `["order", "name"]`                      |
| `Newsletter` | `title`, `pdf_file` (`newsletters/`, `.pdf` only), `thumbnail` (`newsletters/thumbnails/`), `issue_date`, `is_published`, timestamps                                                                                 | `["-issue_date", "-created_at"]`         |
| `Founder`    | `name`, `photo` (`profiles/`), `order`, `is_active`, timestamps                                                                                                                                                      | `["name"]` (API orders by `order`, `id`) |
| `Event`      | `title`, `description`, `photo` (`events/`), `category` (`flagged` / `internals` / `special` / `podcasts`), `status` (`live` / `upcoming` / `recent`), `start_date`, `location`, `is_published`, `order`, timestamps | `["order", "start_date"]`                |
| `Podcast`    | `title`, `playlist_url`, `order`, `is_active`                                                                                                                                                                        | `["order", "id"]`                        |
| `Spotlight`  | `name`, `achievement`, `photo` (`spotlights/`), `order`, `is_published`, timestamps                                                                                                                                  | `["order", "created_at"]`                |

Seed data for the initial team roster and events is included in Django migrations and applied via `python manage.py migrate`.

---

## 6. Public API Requirements (`backend/content/urls.py`)

All endpoints are read-only (`GET`) and allow anonymous access subject to DRF throttling.

| Endpoint                          | Description                                                                                                          |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `GET /`                           | Service health check JSON                                                                                            |
| `GET /api/newsletters/`           | Published newsletters (`read_url`, `thumbnail_url`; no raw `pdf_url`)                                                |
| `GET /api/newsletters/<id>/read/` | Inline PDF response (`Cache-Control: no-store, private`, `X-Content-Type-Options: nosniff`, `xframe_options_exempt`) |
| `GET /api/founders/`              | Active founders ordered by `order`, `id`                                                                             |
| `GET /api/core-members/`          | Active core members (supports optional `?category=` filter)                                                          |
| `GET /api/team/`                  | Active core members grouped by category                                                                              |
| `GET /api/events/`                | Published events                                                                                                     |
| `GET /api/podcasts/`              | Active podcasts with resolved `thumbnail_url`                                                                        |
| `GET /api/spotlights/`            | Published spotlight achievements                                                                                     |
| `GET /api/seasonal/`              | Current season object (`{"season": "..."}`)                                                                          |
| `GET /api/site-content/`          | Combined payload: `seasonal`, `newsletters`, `founders`, `core_members`, `events`, `spotlights`                      |

---

## 7. Non-Functional & Security Requirements

- **Responsiveness:** Must adapt cleanly across desktop, tablet, and mobile viewports.
- **Database Strictness:** Startup must fail if `DATABASE_URL` (or `POSTGRES_URL` / `POSTGRES_PRISMA_URL`) does not start with `postgres://` or `postgresql://`.
- **Production Hardening (when `DJANGO_DEBUG=False`):**
  - Require a non-empty, strong random `DJANGO_SECRET_KEY`.
  - Enforce `SECURE_SSL_REDIRECT`, HSTS (`31536000s`, subdomains, preload), `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, and `SECURE_PROXY_SSL_HEADER`.
  - Set `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options: DENY`, and `SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"`.
  - Restrict `DJANGO_ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, and `CSRF_TRUSTED_ORIGINS` to exact production domains/origins (`CORS_ALLOW_CREDENTIALS = False`).
- **Frontend Security Headers (`vercel.json` / `frontend/vercel.json`):** SPA fallback rewrite to `/index.html`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY`, and `Permissions-Policy: camera=(), microphone=(), geolocation=()`.
- **Rate Limiting:** DRF enforces `AnonRateThrottle` at `60/minute` per IP. For multi-worker/multi-instance deployments, back Django throttling with a shared Redis cache and add CDN/WAF edge rate limiting for `/api/`, `/media/`, and `/admin/`.
- **Download Deterrence:** Block context menu/dragging on protected media elements, block common save/print/source/DevTools shortcuts, remove raw `pdf_url` from the API, sandbox the PDF iframe without `allow-downloads`, and return `Cache-Control: no-store, private`. _(Note: Browser-level deterrence is not DRM; see [`SECURITY_AND_PRODUCTION_READINESS.md`](SECURITY_AND_PRODUCTION_READINESS.md).)_
- **Secrets Management:** Never commit `.env`, database dumps, credentials, or production secrets to version control.
- **Backups & Durability:** Back up PostgreSQL and uploaded media regularly; rely on persistent disk or Supabase S3 object storage rather than ephemeral container storage.

---

## 8. Environment & Configuration Requirements

### Frontend (`frontend/.env.local` or Vercel env vars)

| Variable       | Required    | Default / Example                                                                                                                                |
| -------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `VITE_API_URL` | Recommended | Defaults in `frontend/src/utils/api.js` to `https://soa-eng-cafe.onrender.com/api`; set to `http://localhost:8000/api` for local development |

### Backend (`backend/.env` or Render env vars)

| Variable                           | Required            | Description / Example                                                                                                         |
| ---------------------------------- | ------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `DATABASE_URL`                     | **Yes**             | PostgreSQL connection URL (`postgresql://user:pass@host:5432/db`). Fallback env names: `POSTGRES_URL`, `POSTGRES_PRISMA_URL`. |
| `DJANGO_SECRET_KEY`                | **Yes (prod)**      | Long random secret (required when `DJANGO_DEBUG=False`)                                                                       |
| `DJANGO_DEBUG`                     | No                  | `True` by default; **must** be `False` in production                                                                          |
| `DJANGO_ALLOWED_HOSTS`             | Yes (prod)          | Comma-separated allowed hosts (e.g., `.onrender.com` or exact custom domain)                                                  |
| `CORS_ALLOWED_ORIGINS`             | Yes (prod)          | Exact frontend origin(s), e.g. `https://soa-eng-cafe.vercel.app`                                                              |
| `CSRF_TRUSTED_ORIGINS`             | Yes (prod)          | Exact frontend origin(s), e.g. `https://soa-eng-cafe.vercel.app`                                                              |
| `DJANGO_MEDIA_ROOT`                | No                  | Local media directory (default `backend/media`; `/var/data/media` on Render)                                                  |
| `USE_SUPABASE_STORAGE`             | No                  | Set `true` to store uploaded media in Supabase S3 storage                                                                     |
| `SUPABASE_S3_ACCESS_KEY`           | If Supabase enabled | S3 access key for the Supabase `media` bucket                                                                                 |
| `SUPABASE_S3_SECRET_KEY`           | If Supabase enabled | S3 secret key for the Supabase `media` bucket                                                                                 |
| `DJANGO_EMAIL_BACKEND` / `EMAIL_*` | Optional (future)   | Currently overridden by `EMAIL_BACKEND = "django.core.mail.backends.dummy.EmailBackend"` in `backend/config/settings.py`      |

---

## 9. Deployment Requirements

### Frontend (Vercel)

- Build command: `cd frontend && npm ci && npm run build` (from root [`vercel.json`](vercel.json))
- Output directory: `frontend/dist`
- Set `VITE_API_URL` to the production Render backend API URL before building.

### Backend (Render — [`render.yaml`](render.yaml))

- Runtime: Python `3.12.11` (`free` plan, `singapore` region)
- Build command: `pip install -r backend/requirements.txt && python backend/manage.py collectstatic --noinput`
- Start command: `cd backend && python manage.py migrate && gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 120`
- Media storage: Supabase S3 storage (`USE_SUPABASE_STORAGE=true`, configured via `SUPABASE_S3_BUCKET`, `SUPABASE_S3_ENDPOINT`, `SUPABASE_S3_REGION`, `SUPABASE_S3_ACCESS_KEY`, `SUPABASE_S3_SECRET_KEY`)

---

## 10. Local Setup & Verification Checklist

1. **Backend:**
   ```bash
   cd backend
   python -m venv venv
   # Activate venv (Windows: venv\Scripts\Activate.ps1 | macOS/Linux: source venv/bin/activate)
   pip install -r requirements.txt
   cp .env.example .env   # Configure a valid PostgreSQL DATABASE_URL
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
2. **Frontend:**
   ```bash
   cd frontend
   npm ci
   # Create frontend/.env.local with VITE_API_URL=http://localhost:8000/api
   npm run dev
   ```
3. **Verification before release:**
   - Run `python manage.py check --deploy` with production env vars.
   - Run `npm run build` (and `npm audit --omit=dev`).
   - Run `pip-audit` against `backend/requirements.txt`.
   - Verify newsletter PDF inline rendering in desktop and mobile browsers (without download affordances).
   - Verify CORS/CSRF behavior between production Vercel origin and Render API.
   - Confirm media persistence across redeploys (Supabase S3 or persistent disk) and test backups/restores.

---

## 11. Known Gaps & Maintenance Notes

- **Email backend:** SMTP configuration is currently commented out in `backend/config/settings.py` and set to the dummy email backend.
- **Test suite alignment:** As noted in [`SECURITY_AND_PRODUCTION_READINESS.md`](SECURITY_AND_PRODUCTION_READINESS.md), several legacy tests assumed empty seeded tables or a removed `Founder.role` field and should be updated.
- **Shared throttling:** In-memory DRF throttling is per worker; move to Redis when running multiple workers/instances.
- **Hardcoded API fallback:** `frontend/src/utils/api.js` falls back to the Render production URL when `VITE_API_URL` is omitted (whereas `README.md` mentions `http://localhost:8000/api`). Always set `VITE_API_URL` explicitly per environment.
- **Seasonal visuals:** `backend/content/season.py` returns four seasons (`winter`, `spring`, `summer`, `autumn`); dedicated effect components currently exist for `Autumn.jsx` and `Winter.jsx`.
