# SOA English Café

A responsive React website for SOA English Café, built with Vite. The site
includes a theme-aware header, hero video, About section, Substack subscription
card, and social footer.

## Requirements

- **Node.js** `20.19` or newer, or Node.js `22.12` or newer
- **npm** (included with Node.js)
- A modern browser

Check your versions:

```bash
node --version
npm --version
```

The Node.js requirement comes from the installed Vite version.

## Project layout

The application is inside the `frontend` directory:

```text
soa-eng-cafe/
├── frontend/
│   ├── public/                  # Files served from the site root
│   ├── src/
│   │   ├── assets/              # Imported images and media
│   │   ├── components/          # Header, Hero, About, Substack, and cards
│   │   ├── pages/               # Newsletter archive page
│   │   ├── style/               # Component styles
│   │   ├── utils/               # Substack configuration
│   │   ├── App.jsx              # Main application component
│   │   ├── main.jsx             # React entry point
│   │   └── style.css            # Global styles
│   ├── index.html
│   ├── package.json
│   └── package-lock.json
├── backend/
│   ├── config/                  # Django project settings and URLs
│   ├── content/                 # Models, admin, serializers, and API
│   ├── manage.py
│   └── requirements.txt
└── README.md
```

## Installation

From the repository root:

```bash
cd frontend
npm ci
```

`npm ci` uses `package-lock.json` to install the exact dependency versions.
Use `npm install` instead when intentionally changing dependencies.

## Run locally

```bash
cd frontend
npm run dev
```

Open the local URL printed by Vite, normally:

```text
http://localhost:5173/
```

The development server supports hot reload.

The newsletter page reads published PDFs from the Django API and displays the
selected issue in an embedded ebook-style PDF viewer.

## Django backend setup

The backend is a separate Django project inside `backend`.

### Create the Python environment

From the repository root:

```bash
cd backend
python -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Initialize and run Django

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API runs at `http://localhost:8000/api/`, and the admin runs at
`http://localhost:8000/admin/`.

### Backend dependencies

| Package | Purpose |
|---|---|
| `Django` | Django project and admin |
| `djangorestframework` | Read-only JSON API |
| `django-cors-headers` | Allows the Vite frontend to call the API |
| `Pillow` | Image upload support |

Uploaded PDFs and profile photos are stored in `backend/media`.

### Content API

Use the Django admin to publish content. The frontend polls these endpoints
every 30 seconds, so admin updates appear without rebuilding the frontend.

| Endpoint | Content |
|---|---|
| `GET /api/newsletters/` | Published newsletter PDFs |
| `GET /api/newsletters/<id>/read/` | Inline, iframe-readable PDF |
| `GET /api/founders/` | Active founder profiles |
| `GET /api/core-members/` | Active core member profiles |

Newsletter records require a title, PDF, and issue date. Crew and founder
records require a name, role, quote, and photograph.

Core member records require a name, role, quote, photograph, and session.

The newsletter list includes a `read_url` for the inline PDF endpoint. The
frontend uses this URL in its embedded PDF viewer.

## Available scripts

Run these from `frontend`:

| Command | Description |
|---|---|
| `npm run dev` | Start the Vite development server |
| `npm run build` | Create a production build in `frontend/dist` |
| `npm run preview` | Preview the production build locally |

Example production check:

```bash
npm run build
npm run preview
```

## Dependencies

### Runtime dependencies

| Package | Purpose |
|---|---|
| `react` | Component-based UI library |
| `react-dom` | Renders React components into the browser |
| `lucide-react` | Header icons such as menu, theme, and close icons |

### Development dependencies

| Package | Purpose |
|---|---|
| `vite` | Development server and production bundler |
| `@vitejs/devtools` | Vite development tooling |
| `@vitejs/devtools-rolldown` | Rolldown integration for Vite development tooling |
| `@vitejs/devtools-vite` | Vite integration for development tooling |

The exact resolved versions are recorded in `frontend/package-lock.json`.

The Substack component also renders the social footer.

## Configuration

### Frontend API URL

The frontend defaults to:

```text
http://localhost:8000/api
```

To use another backend, create `frontend/.env.local`:

```text
VITE_API_URL=https://your-backend.example/api
```

Restart the Vite development server after changing this value.

### Substack

The subscription embed is configured in:

```text
frontend/src/utils/substackConfig.js
```

Set the Substack subdomain:

```js
export const SUBSTACK_USERNAME = "soaenglishcafe";
```

The application builds the embed URL from that value:

```text
https://<SUBSTACK_USERNAME>.substack.com/embed
```

### Theme

The active theme is managed by `App.jsx`. It sets:

```html
<body data-theme="light">
```

or:

```html
<body data-theme="dark">
```

Theme-specific component styles use these `data-theme` selectors.

### Media

Hero videos are loaded from `frontend/public`:

- `light_theme_hero.mp4`
- `dark_theme_hero.mp4`

Imported theme artwork lives in `frontend/src/assets`.

## Build and deployment

Create the production build:

```bash
cd frontend
npm run build
```

The generated static site is written to:

```text
frontend/dist
```

Deploy the contents of `frontend/dist` to a static host. Set `VITE_API_URL`
at build time when the Django API is hosted on a different domain.

For local production preview:

```bash
npm run preview
```

## Common troubleshooting

### `npm ci` fails

Make sure Node.js satisfies the Vite requirement, then remove stale installed
packages and retry:

```bash
rm -rf node_modules
npm ci
```

On Windows PowerShell:

```powershell
Remove-Item -Recurse -Force node_modules
npm ci
```

### Vite reports an unsupported Node.js version

Upgrade Node.js to `20.19+` or `22.12+`, then run:

```bash
node --version
npm --version
```

### Substack embed does not load

- Confirm `SUBSTACK_USERNAME` is the subdomain before `.substack.com`.
- Confirm the Substack account allows embedding.
- Check the browser console for blocked iframe or network errors.
