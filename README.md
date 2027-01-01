# SOA English Café

A responsive, full-stack website for **SOA English Café**, built using React, Vite, and Django. The platform showcases the club's identity, team members, events, achievements, and newsletters through a dynamic, theme-aware interface backed by a Django content management system.

## Architecture

The following diagram illustrates the frontend architecture, backend API, content management workflow, and external Substack integration.

[![Architecture Diagram](https://gitdiagram.com/pandacoder251/soa-eng-cafe/diagram.png)](https://gitdiagram.com/pandacoder251/soa-eng-cafe)

[![Generated with GitDiagram](https://gitdiagram.com/diagram-badge.svg)](https://gitdiagram.com/pandacoder251/soa-eng-cafe)

## Features

- **Responsive Interface:** Designed for desktop, tablet, and mobile screens.
- **Dynamic Theming:** Light and dark themes with theme-specific artwork and styling.
- **Homepage:** Hero section, club introduction, latest newsletter carousel, and social links.
- **Core Team:** Django Admin-managed member profiles with interactive hover effects.
- **Founders:** Dedicated page showcasing founder profiles and photographs.
- **Events and Podcasts:** Admin-managed events and YouTube playlists.
- **Newsletter Archive:** Published newsletter collection with an embedded PDF reader.
- **Spotlight:** Achievement showcase featuring photographs and recognition.
- **Seasonal Effects:** Backend-controlled seasonal animations for autumn, winter, spring, and summer.
- **Substack Integration:** Embedded newsletter subscription interface.
- **Dynamic Content Management:** Django Admin for publishing and managing website content.
- **Automatic Content Updates:** Frontend polls the backend every 30 seconds to retrieve published content.

## Tech Stack

```drawio width=800
<mxfile>
  <diagram id="SkXwZKnP0Lwh4qFfKfid" name="Page-1">
    <mxGraphModel>
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

| Layer | Technologies |
|---|---|
| Frontend | React 19, Vite 8, JavaScript |
| Styling | CSS3, Responsive CSS, CSS Variables |
| Icons | Lucide React 1.90 |
| Backend | Python, Django 6.1 |
| API | Django REST Framework 3.18 |
| Database | PostgreSQL via `DATABASE_URL` |
| Media Handling | Pillow 13, PyMuPDF 2.3 |
| CORS | django-cors-headers 4.9 |
| Integration | Substack Embed |
| Development Tools | Git, GitHub, VS Code |

## Project Structure

```text
soa-eng-cafe/
│
├── frontend/
│   ├── public/
│   │   ├── light_theme_hero.mp4
│   │   └── dark_theme_hero.mp4
│   │
│   ├── src/
│   │   ├── assets/                 # Images and imported media
│   │   ├── components/
│   │   │   ├── seasonal/
│   │   │   │   ├── SeasonalLayer.jsx
│   │   │   │   ├── Autumn.jsx
│   │   │   │   └── Winter.jsx
│   │   │   ├── Header.jsx
│   │   │   ├── Hero.jsx
│   │   │   ├── About.jsx
│   │   │   ├── Newsletter_card.jsx
│   │   │   └── Substack.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── Core.jsx
│   │   │   ├── Event.jsx
│   │   │   ├── Founder.jsx
│   │   │   ├── Newsletter.jsx
│   │   │   └── Spotlight.jsx
│   │   │
│   │   ├── style/
│   │   ├── utils/
│   │   │   ├── api.js
│   │   │   └── substackConfig.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── style.css
│   │
│   ├── index.html
│   ├── package.json
│   └── package-lock.json
│
├── backend/
│   ├── config/
│   ├── content/
│   │   ├── models.py
│   │   ├── admin.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── season.py
│   ├── media/
│   ├── manage.py
│   └── requirements.txt
│
└── README.md
```

## Prerequisites

Make sure the following are installed:

- Node.js **20.19+** or **22.12+**
- npm
- Python 3.10+
- PostgreSQL 16+ for local development
- Git
- A modern web browser

Check installed versions:

```bash
node --version
npm --version
python --version
```

The Node.js requirement is based on the installed Vite version.

## Installation and Setup

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd <project-directory>
```

The approved team roster is included in Django migrations and will be seeded automatically by `migrate`.

### 1. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm ci
```

Start the development server:

```bash
npm run dev
```

Open the URL provided by Vite, normally:

```text
http://localhost:5173/
```

The development server supports hot module replacement.

### 2. Backend Setup

Open another terminal from the repository root:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Install backend dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Local development uses the existing `backend/db.sqlite3` database by default.
Set `USE_POSTGRES=true` to use PostgreSQL instead.

For a local PostgreSQL installation:

1. Install PostgreSQL and remember the password for the `postgres` user.
2. Create a database named `soa_eng_cafe`.
3. Copy `backend/.env.example` to `backend/.env`.
4. Replace `CHANGE_ME` in `DATABASE_URL` with the PostgreSQL password.

The local URL format is:

```text
postgresql://postgres:YOUR_PASSWORD@localhost:5432/soa_eng_cafe
```

If the password contains URL-special characters such as `@`, `#`, `/`, or `:`, URL-encode those characters.

Docker is an alternative for developers who already have Docker:

```bash
docker run --name soa-eng-cafe-postgres \
  -e POSTGRES_PASSWORD=change_me \
  -e POSTGRES_DB=soa_eng_cafe \
  -p 55432:5432 \
  -v soa-eng-cafe-postgres-data:/var/lib/postgresql/data \
  -d postgres:16-alpine
```

For that container, use:

```text
postgresql://postgres:change_me@localhost:55432/soa_eng_cafe
```

Initialize PostgreSQL. The team data migration runs automatically:

```bash
python manage.py migrate
```

When `USE_POSTGRES=true`, the Django settings require a valid PostgreSQL
`DATABASE_URL`. Without that setting, local development uses SQLite.

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the Django development server:

```bash
python manage.py runserver
```

The backend API is available at:

```text
http://localhost:8000/api/
```

The Django administration panel is available at:

```text
http://localhost:8000/admin/
```

## Content Management System

The project uses Django Admin as its content management interface.

Administrators can publish and manage website content without modifying frontend code or rebuilding the application.

| Content | Management Requirements |
|---|---|
| Newsletters | Title, PDF file, issue date, publication state |
| Founders | Name, photograph, display order, active state |
| Core Members | Name, role, category, quote, photo, session, display order, active state |
| Events | Title, description, category, status, date, location, photo, order, publish state |
| Podcasts | Title, YouTube playlist URL, display order, active state |
| Spotlights | Name, achievement, photograph, order, publish state |

Uploaded PDFs and profile photographs are stored in:

```text
backend/media/
```

Only published or active records are exposed through the public API.

## Content API

The Django REST Framework backend provides read-only public endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/newsletters/` | Retrieves published newsletters |
| GET | `/api/newsletters/<id>/read/` | Serves newsletter PDFs inline |
| GET | `/api/founders/` | Retrieves active founder profiles |
| GET | `/api/core-members/` | Retrieves active Core Members |
| GET | `/api/team/` | Retrieves Core Members grouped by category and display order |
| GET | `/api/events/` | Retrieves published events |
| GET | `/api/podcasts/` | Retrieves active podcasts and YouTube playlist URLs |
| GET | `/api/spotlights/` | Retrieves published achievements |
| GET | `/api/seasonal/` | Retrieves the current season |
| GET | `/api/site-content/` | Retrieves combined public content and seasonal information |

### API Integration

The React frontend communicates with the Django backend through a centralized API client:

```text
frontend/src/utils/api.js
```

The API client handles collection requests and periodically refreshes published content.

The frontend polls the backend periodically, allowing administrators to publish updates through Django Admin without requiring a new frontend deployment. Core Members, Founders, Events, Podcasts, Newsletters, and Spotlights are managed in Django Admin; public pages read them through the corresponding API endpoints.

Admin changes are shared by all users of the same deployed backend. PostgreSQL stores profile records and other application data; media files still require persistent storage or object storage. A fork with a fresh database receives migration seed data, but subsequent Admin edits belong to that fork's database and media storage.

The newsletter API includes a `read_url` field that provides an inline PDF endpoint for the embedded newsletter reader.

The combined `site-content` endpoint provides the public collections and current seasonal information in a single response.

## Application Routes

| Route | Page | Description |
|---|---|---|
| `/` | Homepage | Hero, About, newsletter carousel, and social footer |
| `/core` | Core Team | Member profiles and interactive photographs |
| `/events` | Events | Live, upcoming, and recent events |
| `/newsletter` | Newsletter Archive | Published newsletters and PDF reader |
| `/spotlight` | Spotlight | Published achievements and recognitions |

Founder profiles are currently presented through the Founders page/component.

## Seasonal Effects

The website includes a dynamic seasonal effects system controlled by the Django backend.

The seasonal layer retrieves the current season and renders the corresponding frontend effect.

Supported seasons:

- Spring
- Summer
- Autumn
- Winter

Relevant components:

```text
frontend/src/components/seasonal/
├── SeasonalLayer.jsx
├── Autumn.jsx
└── Winter.jsx
```

The backend determines the active season through:

```text
backend/content/season.py
```

## Substack Integration

The Substack subscription interface is configured in:

```text
frontend/src/utils/substackConfig.js
```

Set the Substack username:

```javascript
export const SUBSTACK_USERNAME = "soaenglishcafe";
```

The application generates the subscription embed URL:

```text
https://soaenglishcafe.substack.com/embed
```

The Substack component also integrates the website's social footer.

## Configuration

### Frontend API URL

By default, the frontend connects to:

```text
/api (proxied by Vite to the local backend at http://127.0.0.1:8000)
```

If the local backend runs on a different port, set `VITE_API_PROXY_TARGET`
before starting Vite, for example:

```bash
VITE_API_PROXY_TARGET=http://127.0.0.1:8001 npm run dev
```

To configure another backend URL, create:

```text
frontend/.env.local
```

Add:

```env
VITE_API_URL=https://your-backend.example/api
```

Restart the Vite development server after changing environment variables.

### Backend Environment Variables

Use the provided `backend/.env.example` as the configuration template.

Configure the following in your deployment environment:

- `DATABASE_URL` pointing to PostgreSQL
- `DJANGO_DEBUG=False`
- A secure, randomly generated `DJANGO_SECRET_KEY`
- Appropriate allowed hosts
- Exact CORS origins

Production settings should enforce HTTPS, secure cookies, HSTS, strict CORS policies, and API throttling.

Never commit production secrets or private environment files to GitHub.

## Available Frontend Scripts

Run these commands from the `frontend` directory.

| Command | Description |
|---|---|
| `npm run dev` | Starts the Vite development server |
| `npm run build` | Creates the production build |
| `npm run preview` | Previews the production build locally |

### Production Build

```bash
npm run build
```

The generated production files are stored in:

```text
frontend/dist/
```

Preview the production build:

```bash
npm run preview
```

## Deployment

### Frontend

Vercel deployment:

```bash
cd frontend
npm run build
```

Import the repository into Vercel, set the project root to `frontend`, and configure:

- `VITE_API_URL=https://your-render-service.onrender.com/api`
- Build command: `npm run build`
- Output directory: `dist`

The included `vercel.json` provides SPA rewrites and security headers.

### Backend

Render deployment:

1. Create a new Blueprint from the repository root.
2. Render reads `render.yaml`.
3. Set `CORS_ALLOWED_ORIGINS` to the exact Vercel origin.
4. Set `CSRF_TRUSTED_ORIGINS` to the exact Vercel origin.
5. Set SMTP environment variables in Render.
6. Deploy the Blueprint.

The Blueprint provisions PostgreSQL, a starter web service, a persistent media disk, and a generated Django secret key. The web start command applies migrations before Gunicorn starts. `DATABASE_URL` is injected from the PostgreSQL database service.

The exact Vercel origin for this project is:

```text
https://soa-eng-cafe.vercel.app
```

If a custom frontend domain is added, add that exact origin to both CORS and trusted CSRF origins.

For a production domain, replace `.onrender.com` in `DJANGO_ALLOWED_HOSTS` with the exact Render/custom domain.

The frontend and backend can be hosted independently.

### Migrating Existing SQLite Data

The repository previously used `backend/db.sqlite3`. Existing records can be exported from SQLite and loaded into PostgreSQL:

Create a temporary `backend/config/settings_sqlite_export.py` file containing:

```python
from .settings import *

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
```

This temporary settings module imports the normal Django settings, then replaces the database connection with the old SQLite file. It requires `DATABASE_URL` to be present because the normal settings module validates it before the SQLite override is applied.

Run the export:

```bash
cd backend
DJANGO_SETTINGS_MODULE=config.settings_sqlite_export python manage.py dumpdata \
  --natural-foreign --natural-primary \
  --exclude contenttypes --exclude auth.permission > ../sqlite_data.json
```

Delete the temporary settings module after the export. The normal application configuration remains PostgreSQL-only.

Before loading a fixture into a new PostgreSQL database:

```bash
python manage.py migrate
python manage.py flush --no-input
python manage.py loaddata ../sqlite_data.json
```

If the fixture contains admin log entries that reference removed models, export `contenttypes` and `auth.permission` support rows first and load them before the application fixture:

```bash
DJANGO_SETTINGS_MODULE=config.settings_sqlite_export python manage.py dumpdata \
  contenttypes auth.permission --natural-foreign --natural-primary \
  > ../sqlite_support.json
python manage.py loaddata ../sqlite_support.json
python manage.py loaddata ../sqlite_data.json
```

The fixture contains database records and password hashes. Do not commit it or upload it to a public location.

## Troubleshooting

### npm ci fails

Check the installed Node.js version:

```bash
node --version
```

If necessary, remove the existing dependencies and reinstall:

**Linux / macOS:**

```bash
rm -rf node_modules
npm ci
```

**Windows PowerShell:**

```powershell
Remove-Item -Recurse -Force node_modules
npm ci
```

### Vite reports an unsupported Node.js version

Upgrade Node.js to version 20.19+ or 22.12+.

### Substack embed does not load

- Verify `SUBSTACK_USERNAME` in `substackConfig.js`.
- Ensure the username is the Substack subdomain, not the complete URL.
- Check whether the Substack account permits embedding.
- Inspect browser console errors for blocked iframe or network requests.

### Frontend cannot connect to the backend

- Ensure Django is running.
- Verify the configured `VITE_API_URL`.
- Check Django CORS settings.
- Verify that the API endpoints are accessible.
- Restart Vite after changing environment variables.

### Newsletter PDF does not display

- Verify that the newsletter has been published.
- Ensure the PDF file exists in backend media storage.
- Check the generated `read_url`.
- Confirm that the PDF endpoint supports inline browser rendering.

## License

Refer to the repository's license file for usage and distribution terms.
