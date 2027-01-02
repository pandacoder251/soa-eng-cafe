# Deployment and Operations

This guide covers the existing React/Vite frontend, Django API, Supabase PostgreSQL database and S3-compatible Storage, Vercel, Render, and GitHub Actions. It does not create a new database or migrate content between projects, reset, or delete existing data. The deployment applies forward Django schema migrations.

## Audit findings

The source defines a DRF `DefaultRouter`, so `/api/` is a valid API index on a running backend. The actual content routes include `/api/team/`, `/api/newsletters/`, `/api/founders/` (Site Founder profiles), `/api/events/`, and `/api/spotlights/`.

The public frontend was calling `https://soa-eng-cafe-api-vmfh.onrender.com/api/`, which responds to API requests but does not allow the production Vercel origin. The Render dashboard's existing Python service is `soa-eng-cafe`, at `https://soa-eng-cafe.onrender.com`; its `/healthz/` reports the database and storage as healthy, and its API allows the production Vercel origin. The old `soa-eng-cafe-api.onrender.com` hostname returns Render 404s. The frontend and health monitors now target the verified service.

The checked-in Render manifest previously duplicated two storage variables and lacked a health check. It now declares `/healthz/`, applies migrations with `--noinput`, and disables Render's automatic Git deploy so deployment can be gated by CI. The Vercel config similarly disables Git-triggered deployment. Configure the GitHub deploy-hook secrets below before relying on automatic deployments.

## Runtime versions

- Python: `.python-version` pins Render and CI to 3.14.10. The installed Django version requires Python 3.12 or newer.
- Node.js: Vite's engine requirement is `^20.19.0 || >=22.12.0`; `frontend/package.json` records that requirement. CI uses Node 24.
- Install the Python packages in `backend/requirements.txt` and the frontend packages from `frontend/package-lock.json`.

## Local development

From the repository root:

```bash
cp backend/.env.example backend/.env
cd backend
python -m venv venv
```

Activate the virtual environment (`source venv/bin/activate` on Linux/macOS, or `venv\Scripts\Activate.ps1` in PowerShell), then:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8000
```

The supplied example config uses local SQLite. For local PostgreSQL, uncomment and edit `DATABASE_URL` in `backend/.env`, and set `USE_POSTGRES=true`.

In another terminal:

```bash
cd frontend
npm ci
npm run dev
```

Vite serves the frontend on `http://localhost:5173` and proxies `/api` to `http://127.0.0.1:8000`. Set `VITE_API_PROXY_TARGET` if Django is listening on another local port. Do not set a production `VITE_API_URL` in a local `.env` unless intentionally overriding that proxy.

## Supabase PostgreSQL

1. Use the existing Supabase project; do not create or reset a database for this deployment.
2. In Supabase, copy a PostgreSQL connection string appropriate for the Render service. Prefer the transaction pooler when using its pooler host and port (commonly 6543); use the port Supabase displays for the selected connection mode.
3. Configure `DATABASE_URL` in Render with `sslmode=require`. URL-encode special characters in the password.
4. Set `USE_POSTGRES=true`. The Django settings now fail explicitly if this is true without a PostgreSQL `DATABASE_URL`.
5. Render applies forward migrations at startup with `python manage.py migrate --noinput`. Take a database backup before schema changes; never use `flush` on production.

The backend enforces SSL for database connections when `DJANGO_DEBUG=False`. Local development can connect to a PostgreSQL server without TLS; an explicit `sslmode` in `DATABASE_URL` remains respected.

`backend/.env.production.example` shows the variable names and URL shape with placeholders only. Do not copy its placeholder values literally.

## Supabase Storage

1. In the existing Supabase project, create or confirm the `media` bucket.
2. In Supabase Storage settings, obtain the S3-compatible access key, secret key, endpoint, and region for that project.
3. Set `USE_SUPABASE_STORAGE=true` only after all four values are configured in Render. The Django settings fail at startup with the missing variable names if storage is enabled but incomplete.
4. Configure `SUPABASE_S3_BUCKET=media`, `SUPABASE_S3_ENDPOINT`, `SUPABASE_S3_REGION`, `SUPABASE_S3_ACCESS_KEY`, and `SUPABASE_S3_SECRET_KEY`.
5. Keep the bucket and keys in the same Supabase project as the database and existing media. Never place these credentials in Vercel or Git.

When storage is disabled, Django uses local `backend/media/`, which is ephemeral on Render unless a persistent disk is separately provisioned. The current manifest does not create a disk because the intended production media backend is Supabase Storage. The health endpoint reports whether storage is configured; it does not write test objects to the bucket.

## Render backend

Use the existing Render service that is actually serving the API. The dashboard currently shows service `soa-eng-cafe` in Ohio, while `render.yaml` proposes `soa-eng-cafe-api` in Singapore. Do not sync the Blueprint until that name/region mismatch is reconciled; avoid creating a duplicate service or database.

The Blueprint expects the repository root as its service root and:

- installs `backend/requirements.txt`;
- collects static files into `backend/staticfiles/`;
- applies migrations before Gunicorn starts;
- serves WSGI through Gunicorn on Render's `$PORT`;
- uses `/healthz/` as the Render health check;
- uses Supabase PostgreSQL and Storage values provided in Render's environment.

Set these Render values:

| Variable | Value |
|---|---|
| `DJANGO_SECRET_KEY` | Long random secret; use Render's generated value or a secret manager |
| `DJANGO_DEBUG` | `False` |
| `DJANGO_ALLOWED_HOSTS` | `.onrender.com` (or exact comma-separated Render/custom hosts) |
| `DATABASE_URL` | Existing Supabase PostgreSQL URL with SSL |
| `USE_POSTGRES` | `true` |
| `CORS_ALLOWED_ORIGINS` | `https://soa-eng-cafe-one.vercel.app` and `https://soa-english-cafe.vercel.app`, plus any other required exact origins |
| `CSRF_TRUSTED_ORIGINS` | `https://soa-eng-cafe-one.vercel.app` and `https://soa-english-cafe.vercel.app`, plus any other required exact origins |
| `USE_SUPABASE_STORAGE` | `true` only when all S3 values below are present |
| `SUPABASE_S3_BUCKET` | `media` |
| `SUPABASE_S3_ENDPOINT` | Supabase S3-compatible endpoint |
| `SUPABASE_S3_REGION` | Region shown in Supabase Storage settings |
| `SUPABASE_S3_ACCESS_KEY` | Supabase S3 access key (secret) |
| `SUPABASE_S3_SECRET_KEY` | Supabase S3 secret key (secret) |

The code always includes the site's exact production Vercel origin in CORS and CSRF settings, while retaining additional configured origins. After the new code is deployed, verify the live CORS response rather than assuming a Render save succeeded.

Email is currently disabled in Django (`django.core.mail.backends.dummy.EmailBackend`); the older SMTP variables are not consumed by the application.

`render.yaml` uses `autoDeployTrigger: 'off'` to avoid deploying before CI passes. Create a Render Deploy Hook on the correct existing API service (Settings → Deploy → Deploy Hook) and save its URL as the GitHub Actions repository secret `RENDER_DEPLOY_HOOK_URL`. Treat that URL like a password.

## Vercel frontend

Configure the Vercel project to use the **repository root** as its Root Directory so the root `vercel.json` is applied. It installs and builds from `frontend/`, publishes `frontend/dist/`, applies SPA rewrites and security headers, and disables Git-triggered deployments so the CI workflow can gate deploys.

Set this Vercel environment variable for Production (and Preview if used):

| Variable | Value |
|---|---|
| `VITE_API_URL` | `https://soa-eng-cafe.onrender.com/api` |

The `/api` suffix is required because the client appends paths such as `team/` and `newsletters/`. Vite embeds this value at build time; changing it requires a new deployment. Do not configure Django database or Supabase secrets in Vercel.

Create a Vercel Deploy Hook for branch `main` and the Production environment under Project Settings → Git → Deploy Hooks. Store its URL as the GitHub Actions repository secret `VERCEL_DEPLOY_HOOK_URL`. Do not paste the hook URL into an issue, log, or chat.

If the Vercel project currently has its Root Directory set to `frontend`, either change it to the repository root or keep the frontend config and build settings aligned. Do not use both build paths inconsistently.

## GitHub Actions

`.github/workflows/ci-deploy.yml` runs frontend installation/build, Django production checks, migration drift and migration-application checks, static collection, and Django tests for pull requests and pushes to `main`. Deploy hooks run only on `main` after both test jobs succeed. The hook URLs are read from repository secrets and are not printed.

Vercel and Render deployments run as independent jobs: a missing Render hook does not block the Vercel deployment, and a missing Vercel hook does not block Render.

Add these repository secrets under GitHub → Settings → Secrets and variables → Actions:

- `RENDER_DEPLOY_HOOK_URL`: deploy hook from the existing working Render API service.
- `VERCEL_DEPLOY_HOOK_URL`: Production deploy hook for branch `main`.

`.github/workflows/uptime.yml` checks the public frontend, backend health endpoint, and CORS response every 15 minutes. A failed check marks the Actions run as failed; configure GitHub notifications for the repository to receive alerts.

Once both hooks are configured, verify that Vercel Git deployment is disabled for this project and Render's `autoDeployTrigger` is set to `off`. This avoids deploying a commit before CI has passed or building it twice.

## API routes and health

The `DefaultRouter` provides `/api/` and the public content routes:

- `/api/team/`
- `/api/core-members/`
- `/api/founders/`
- `/api/events/`
- `/api/podcasts/`
- `/api/newsletters/`
- `/api/spotlights/`
- `/api/seasonal/`
- `/api/site-content/`

`/healthz/` returns HTTP 200 when Django can execute `SELECT 1` against the configured database. It returns HTTP 503 on database failure without disclosing connection details. Its storage field reports local storage or complete Supabase configuration; it does not test bucket permissions by writing data.

## Database migrations

Review model changes and generate migrations locally:

```bash
cd backend
python manage.py makemigrations --check --dry-run
python manage.py makemigrations
python manage.py migrate
```

Commit migration files with the model changes. CI verifies no model changes are missing migrations and applies migrations to an isolated SQLite database. Production migration execution is part of the Render start command; it never resets tables or data.

## Troubleshooting

### 404 at `/api/` or another API path

Check the hostname first. The verified service is `soa-eng-cafe.onrender.com`; `soa-eng-cafe-api.onrender.com` returns Render 404s, and the previous `soa-eng-cafe-api-vmfh.onrender.com` host does not have the current health endpoint or production CORS configuration. A Render-level 404 means the hostname is not mapped to the expected service; a Django 404 means the service is reached but the route is unknown. Use the active service hostname and the exact routes listed above.

### 500 from Render

Open the correct service's latest deploy logs. Check `DATABASE_URL`, `DJANGO_SECRET_KEY`, migrations, and—when enabled—all Supabase S3 settings. The Django settings now fail clearly on a missing PostgreSQL URL when `USE_POSTGRES=true` and on incomplete S3 configuration when `USE_SUPABASE_STORAGE=true`. Do not paste logs containing environment values into public issues.

### Browser reports CORS failure

The browser's `Origin` must exactly match an entry in `CORS_ALLOWED_ORIGINS`, including scheme and hostname and without a trailing slash. The currently assigned production site is `https://soa-eng-cafe-one.vercel.app`. Add `https://soa-english-cafe.vercel.app` to the Vercel project's Domains settings before using that alternate hostname. Check the live API response for `Access-Control-Allow-Origin`; an HTTP 200 from curl alone does not prove that browser CORS is working.

### CSRF failure

For browser POSTs that use Django CSRF protection, add the exact frontend origin to `CSRF_TRUSTED_ORIGINS`. The public content API is read-only; Django Admin should remain on the backend domain and use Django's CSRF protections.

### Database health check returns 503

Check the Supabase project/host, pooler mode and port, URL-encoded password, SSL setting, network reachability, and connection limits. Confirm the Render service uses the same Supabase project that contains the expected content. The health response intentionally does not include credentials or database exception text.

### Media or Storage errors

Confirm the `media` bucket exists in the same Supabase project, the endpoint and region match that project, all S3 keys are present, and `USE_SUPABASE_STORAGE=true`. The API serves a tracked local media copy when one exists and falls back to Supabase Storage for other files; Render's local filesystem is not durable for newly uploaded media. A configured health result does not prove bucket permissions.

If Supabase returns `NoSuchKey`, the repository includes a media repair command. From an authorized Render shell or one-off job with the service's environment, run `python manage.py sync_media --dry-run` from `backend/` and review the proposed uploads and database path changes. Then run `python manage.py sync_media` to upload missing repository media and apply the reviewed path updates. The command does not delete storage objects.

### Static files missing

Check the Render build logs for `collectstatic --noinput`, confirm WhiteNoise is installed and in `MIDDLEWARE`, and verify `STATIC_ROOT` is `backend/staticfiles/`. Vercel serves the Vite frontend separately; Django media and static URLs are not frontend asset paths.

## Rollback

1. If a Render release fails, use the Render service's Deploys page to redeploy the last known-good deployment.
2. In Vercel Deployments, promote or redeploy the last known-good Production deployment.
3. Revert the Git commit with a normal revert commit if the configuration change caused the failure; do not force-push shared history.
4. Take a Supabase backup before schema changes. Roll back application code independently when possible; do not reverse a data migration unless its reverse operation is known to preserve production data.
5. Re-run `/healthz/`, the API CORS check, and the frontend smoke check after rollback.

