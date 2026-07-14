# Li-Mat Django Migration

This workspace contains a Django rebuild of the Li-Mat Laravel site.

## Structure
- `config/` - Django settings, URL routing, ASGI/WSGI entry points
- `apps/pages/` - shared page routing and page catalog data
- `apps/enrollments/` - enrollment form flow
- `templates/` - Django templates and shared partials
- `static/` - Django override assets and Tailwind source

## Asset strategy
The Django project reuses the existing Laravel `public/` directory as a static source so the original design, icons, and compiled assets stay visually identical during the migration.

## Local run
1. Create a virtual environment.
2. Install Python dependencies from `requirements.txt`.
3. Copy `.env.example` to `.env`.
4. Run `python manage.py migrate`.
5. Start the server with `python manage.py runserver`.

## Frontend build
If you want to rebuild the Tailwind layer for the Django app, run:

```bash
npm install
npm run build:css
```
