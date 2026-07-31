# Deployment — Backend on Railway, Frontend on Vercel

The app is two separately-deployed pieces that talk over HTTPS:

```
Vercel (React static site)  ──HTTPS/CORS──▶  Railway (Django + gunicorn)  ──▶  Railway Postgres
   VITE_API_URL points here ───────────────┘
```

Deploy the **backend first** so you have its URL for the frontend.

---

## 1. Backend → Railway

1. **New Project → Deploy from GitHub repo**, then in the service **Settings → Root Directory** set `backend`.
2. **Add a database**: New → Database → **PostgreSQL**. Railway auto-injects `DATABASE_URL` into the service.
3. **Set environment variables** (Service → Variables):

   | Variable | Value |
   |---|---|
   | `SECRET_KEY` | a long random string (`python -c "import secrets;print(secrets.token_urlsafe(64))"`) |
   | `DEBUG` | `False` |
   | `FRONTEND_URL` | your Vercel URL, e.g. `https://araz.vercel.app` |
   | `CORS_ALLOWED_ORIGINS` | same Vercel URL, e.g. `https://araz.vercel.app` |
   | `PUBLIC_BASE_URL` | the backend's own URL, e.g. `https://araz-api.up.railway.app` (for payment callbacks) |
   | `DATABASE_URL` | *auto-set by Railway — don't add manually* |

   `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` pick up the Railway domain automatically via `RAILWAY_PUBLIC_DOMAIN`. Add custom domains to them if you attach one.

4. **Networking → Generate Domain** to get the public URL. Copy it — the frontend needs it.
5. Build/start are already defined in `backend/railway.json` (collectstatic → migrate → gunicorn). First deploy runs migrations automatically.
6. Create an admin user: Railway service **Shell** → `python manage.py createsuperuser`.

### Media uploads (important)
Railway's filesystem is ephemeral — uploaded product images are wiped on every redeploy. To keep them, add a **Volume** (Service → Settings → Volumes) mounted at e.g. `/data/media`, and set env var `MEDIA_ROOT=/data/media`.

---

## 2. Frontend → Vercel

1. **Add New → Project**, import the repo. Set **Root Directory** to `frontend`.
   Framework preset **Vite** is auto-detected (build `vite build`, output `dist`).
2. **Environment Variables**: add `VITE_API_URL` = the Railway backend URL (no trailing slash), e.g. `https://araz-api.up.railway.app`.
   > This is read at **build time** — after changing it you must redeploy for it to take effect.
3. Deploy. `frontend/vercel.json` handles SPA routing so deep links don't 404.

---

## 3. Connect the two

After both are live, make sure the URLs reference each other:

- Railway `FRONTEND_URL` + `CORS_ALLOWED_ORIGINS` = the **Vercel** URL.
- Vercel `VITE_API_URL` = the **Railway** URL.

If you later add a custom domain on either side, update these and redeploy both.

### Smoke test
1. Open the Vercel site → the storefront loads products (proves API + CORS work).
2. Register/login → succeeds (proves JWT auth cross-origin).
3. A product image displays (proves media URLs are HTTPS-absolute).
4. Visit `https://<backend>/admin/` and log in (proves static files + CSRF).

### Common gotchas
- **CORS error in console** → `CORS_ALLOWED_ORIGINS` doesn't exactly match the Vercel origin (scheme + host, no trailing slash).
- **Frontend calls localhost / 404s** → `VITE_API_URL` wasn't set at build; redeploy Vercel.
- **Mixed-content blocked images** → backend not seeing HTTPS; ensure it's behind Railway's proxy (the `SECURE_PROXY_SSL_HEADER` in settings handles this).
- **Admin login 403 CSRF** → the backend domain isn't in `CSRF_TRUSTED_ORIGINS` (auto-added for the Railway domain; add custom domains manually).
