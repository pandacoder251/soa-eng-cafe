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
│   │   ├── components/          # Header, Hero, About, and Substack
│   │   ├── style/               # Component styles
│   │   ├── utils/               # Substack configuration
│   │   ├── App.jsx              # Main application component
│   │   ├── main.jsx             # React entry point
│   │   └── style.css            # Global styles
│   ├── index.html
│   ├── package.json
│   └── package-lock.json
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

Deploy the contents of `frontend/dist` to a static host. No backend or
environment variables are required by the current application.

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
