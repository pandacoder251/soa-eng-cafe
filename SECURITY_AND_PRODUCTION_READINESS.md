# Security and Production Readiness Report

## Scope

This report covers the current frontend, Django API/admin, newsletter PDF reader, media handling, traffic throttling, bot-spam exposure, and production deployment readiness.

## Download deterrence

The frontend now:

- Disables browser context menus on the site.
- Disables text selection and copying.
- Disables image/video/canvas dragging.
- Blocks common save, print, source-view, copy, select-all, and developer-tools shortcuts.
- Removes the direct `pdf_url` from the newsletter API.
- Keeps newsletter PDFs available only through the inline `read_url` endpoint.
- Sandboxes the PDF iframe without `allow-downloads`.
- Sends newsletter PDF responses with `Cache-Control: no-store, private` and `X-Content-Type-Options: nosniff`.

### Hard browser limitation

No website can make displayed content mathematically non-downloadable. A visitor can use a screenshot tool, browser developer tools, operating-system capture, network inspection, or a browser extension. A PDF can also be reconstructed from a displayed page. These controls prevent normal user-interface downloads and casual copying; they do not provide DRM.

For true confidentiality, do not publish the content to the public web. Use authenticated access, encrypted delivery, DRM/licensing, or a paid document platform with server-side entitlement enforcement.

## Security findings

### No high-confidence exploitable vulnerability found

The repository audit did not find a high-confidence, directly exploitable vulnerability in the current code. Important existing controls include:

- Django `DEBUG` defaults to development mode but production requires `DJANGO_SECRET_KEY` when debug is disabled.
- Production enables HTTPS redirect, HSTS, secure cookies, and proxy SSL handling.
- `ALLOWED_HOSTS`, CORS origins, and trusted CSRF origins are environment-configurable.
- DRF read-only viewsets are used for public content.
- Admin and authentication remain Django-managed.
- Newsletter API exposes only published newsletters.
- Site Founder/core/event/spotlight APIs filter inactive or unpublished records.
- Uploaded newsletter PDFs are validated as PDF file extensions by the model.
- PDF responses are inline and frameable for the reader.
- Security headers include `X-Content-Type-Options`, referrer policy, and cross-origin opener policy.

### Security controls to establish before production

1. Set `DJANGO_DEBUG=False`.
2. Set a long random `DJANGO_SECRET_KEY`.
3. Set exact production `DJANGO_ALLOWED_HOSTS`.
4. Set exact frontend origins in `CORS_ALLOWED_ORIGINS`.
5. Set exact frontend origins in `CSRF_TRUSTED_ORIGINS`.
6. Set `VITE_API_URL` to the production API URL before building.
7. Use PostgreSQL or another managed database for production instead of SQLite.
8. Store media in durable object storage or a managed volume; do not rely on ephemeral container storage.
9. Put Django behind a production WSGI server and reverse proxy.
10. Use a CDN/WAF for HTTPS, bot filtering, edge rate limiting, and static/media caching.
11. Rotate any exposed secret keys or admin credentials before deployment.
12. Keep Django, DRF, CORS headers, Pillow, PyMuPDF, React, Vite, and dependencies patched.

## Bot-spam and traffic protection

### Existing application control

DRF has an anonymous throttle of 60 requests/minute per IP:

```python
"DEFAULT_THROTTLE_CLASSES": [
    "rest_framework.throttling.AnonRateThrottle",
],
"DEFAULT_THROTTLE_RATES": {
    "anon": "60/minute",
},
```

This protects DRF API views, including the inline PDF read action. It does not protect static assets, media files, the frontend bundle, or requests handled by the reverse proxy/CDN.

### Production bot-spam design

Use defense in depth:

- CDN/WAF bot management and challenge rules.
- Edge rate limits for `/api/`, `/media/`, `/admin/`, and PDF read URLs.
- Separate stricter limits for `/admin/` and login attempts.
- Cache public static assets and media at the CDN.
- Block known bad bot categories and abusive IPs.
- Require CAPTCHA or challenge only for repeated abusive behavior, not every normal visitor.
- Monitor 4xx/5xx rates, request volume, bandwidth, unique IPs, and geographic anomalies.
- Use a shared Redis cache for Django throttling if multiple application instances are deployed.

The current in-memory Django throttle is per-process. In a multi-worker or multi-instance deployment, a bot may bypass the per-process limit by hitting different workers. A shared Redis cache is recommended for consistent application-level throttling.

### Traffic check

No live production URL, access logs, CDN metrics, or WAF telemetry were provided, so a real traffic check cannot be performed. Static review confirms the application throttle exists, but live bot volume, abusive IPs, bandwidth spikes, and cache-hit rates remain unknown.

To perform the live check, provide:

- Production URL and hosting provider.
- CDN/WAF dashboard export or access logs.
- API/NGINX access logs for at least 24 hours.
- Current request/traffic and bandwidth graphs.
- Admin login attempt logs.

## Production quality checklist

### Passed static checks

- Frontend production build succeeds.
- Django system check succeeds.
- Focused newsletter protection tests pass.
- API tests cover published newsletter filtering, inline PDF reader behavior, active profiles, and core-member API behavior.
- Production security settings are environment-driven.
- Public content APIs are read-only.
- Admin remains protected by Django authentication.
- Newsletter PDF direct `pdf_url` is no longer exposed by the API.
- Frontend production dependency audit reports zero vulnerabilities.

### Quality check results

- Full Django test suite: failed on existing test assumptions and a stale test fixture.
  - Core-member and event API tests expected empty seeded tables but migrations currently seed 69 core members and 11 events.
  - Site Founder test passes `role`, but the current `Founder` model has no `role` field.
- Focused newsletter tests: passed.
- `python manage.py check --deploy` with a strong secret: failed only because `MAILERS["default"]` uses the development-only console email backend.
- `pip-audit`: unavailable because the module is not installed.
- `npm audit --omit=dev`: zero vulnerabilities.

### Required before release

- Run `python manage.py check --deploy` with production environment variables.
- Replace the console email backend with SMTP or another production email backend.
- Run `python manage.py migrate`.
- Run full Django tests.
- Run frontend build and preview.
- Test the PDF reader in Chrome, Firefox, Safari, Edge, mobile browsers, and iframe sandbox behavior.
- Test right-click/drag/select behavior without breaking links or form controls.
- Test keyboard navigation and screen-reader behavior after selection/copy blocking.
- Verify CSP/CORS/CSRF with production origins.
- Configure backup/restore for database and media.
- Configure logging, error monitoring, uptime monitoring, and alerting.
- Configure CDN/WAF rate limits and bot rules.
- Verify HTTPS redirects and HSTS.
- Verify admin MFA or SSO.
- Verify database/media backups and restore drills.
- Load-test public API and media endpoints.
- Confirm current dependency vulnerabilities with `pip-audit` and `npm audit`.

## Why these controls matter

- Context-menu and shortcut blocking reduce casual copying and normal UI downloads.
- Removing `pdf_url` prevents the API from advertising the raw media URL.
- The iframe sandbox without `allow-downloads` prevents iframe-initiated downloads.
- `no-store` prevents PDF responses from being retained by normal browser caches.
- Application throttling limits repeated API requests from one IP.
- CDN/WAF controls protect static/media endpoints that Django throttling cannot see.
- Shared Redis throttling keeps limits consistent across workers/instances.
- Production HTTPS/HSTS/cookie settings protect credentials and sessions.

## Remaining limitation

Browser-level download deterrence is not DRM. A determined user can capture the screen, inspect network traffic, use browser automation, or use a browser extension. Absolute non-downloadability is impossible for content displayed in a public browser.
