# Seatly | Event Ticket Booking System

A full-stack event discovery and ticket booking application built for the Incubyte TDD Kata. Backend: Python + Django REST Framework + PostgreSQL + JWT. Frontend: React + Tailwind CSS.

> Important: this is an AI-assisted starter implementation, not proof that the assessment is complete. Run it, execute the tests, inspect the code, fix issues you find, and be ready to explain every important decision. Do not claim tests passed until you have run them.

## Features

- User registration and JWT login.
- Upcoming event discovery and search by name, venue, or code; category, date and price filters are supported by the API.
- Admin-only event create/update/delete and seat addition (Django staff users).
- Authenticated ticket booking with seat decrement and price snapshot.
- User-only booking cancellation before event start, with seat restoration.
- Database transactions and row-level locking around booking/cancellation.
- Responsive React SPA with discovery, login/register, booking history, and event creation UI.
- Backend tests for booking, overbooking, cancellation, ownership, auth, and permissions.

## Architecture

```text
React SPA (5173) -- JWT / JSON --> Django REST API (8000) --> PostgreSQL (5432)
```

## Run with Docker (recommended)

1. Install Docker Desktop and ensure it is running.
2. Copy `.env.example` to `.env`. Change `POSTGRES_PASSWORD` and `DJANGO_SECRET_KEY` before sharing/deploying.
3. From the project root run:

   ```bash
   docker compose up --build
   ```

4. Open the frontend at http://localhost:5173 and API health at http://localhost:8000/api/health/.
5. Create a normal account in the UI.
6. To create an admin, in another terminal run:

   ```bash
   docker compose exec backend python manage.py createsuperuser
   ```

   Use that staff account to sign in. Admin event creation is exposed in the UI after sign-in only when the `isAdmin` browser flag is set; for the first admin session, use the Django admin at http://localhost:8000/admin/ to create/manage events, or set the flag in browser devtools after verifying staff status. **Before submission, replace this temporary UI admin detection with a proper `/api/auth/me/` endpoint that returns `is_staff`; do not trust a client-side flag for authorization.** The API itself enforces staff permissions.

## Run locally without Docker

### Backend

Requires Python 3.12+ and PostgreSQL 16+. Create a database and configure environment variables (or copy `.env.example` and set `POSTGRES_HOST=localhost`).

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Vite serves the SPA at http://localhost:5173. Set `VITE_API_URL` if the API is not at `http://localhost:8000/api`.

## API quick reference

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/api/auth/register/` | Public | Register |
| POST | `/api/auth/login/` | Public | Obtain JWT access/refresh |
| GET | `/api/events/` | Public | Upcoming events |
| GET | `/api/events/search/?q=&category=&date_from=&date_to=&min_price=&max_price=` | Public | Search/filter |
| POST | `/api/events/` | Admin | Create event |
| PUT/PATCH | `/api/events/{id}/` | Admin | Update event |
| DELETE | `/api/events/{id}/` | Admin | Delete event |
| POST | `/api/events/{id}/book/` | User | Book `{ "tickets": 2 }` |
| POST | `/api/events/{id}/add-seats/` | Admin | Add `{ "seats": 50 }` |
| GET | `/api/bookings/me/` | User | Current user's bookings |
| POST | `/api/bookings/{id}/cancel/` | Booking owner | Cancel booking |

Pass `Authorization: Bearer <access-token>` on protected endpoints.

## Tests

Run backend tests against a PostgreSQL database configured in the environment:

```bash
cd backend
python manage.py test tickets -v 2
```

Run frontend production build:

```bash
cd frontend
npm install
npm run build
```

See [TEST_REPORT.md](TEST_REPORT.md). Do not fill in a passing result until you have run the commands locally.

## Security and engineering notes

- Django password hashing and JWT authentication are used.
- Admin writes are enforced server-side with `is_staff`.
- Booking and cancellation use database transactions and row locks to reduce overselling races. PostgreSQL is required for the intended locking behavior.
- The demo uses short-lived access tokens stored in localStorage. For production, consider secure HttpOnly refresh-token cookies, refresh flow, CSRF strategy, HTTPS, stricter CORS, rate limits, and secrets management.
- Add pagination, email verification, password reset, audit logging, and a proper admin identity endpoint before production.

## My AI Usage

I used ChatGPT to help interpret the assessment requirements, propose the application structure, generate an initial implementation, and draft test cases and setup documentation. I must review and understand the generated code, run the tests, investigate failures, and make my own improvements before submission. I will be transparent in the interview about which parts were AI-assisted and which changes I personally made.

AI assistance accelerated scaffolding, but it does not replace understanding. I should be able to explain the data model, JWT flow, permission checks, transaction boundaries, race conditions, validation, and tests without relying on the generated code.

## AI prompt history requirement

Incubyte asks for the complete, unedited AI chat history for every session in `prompts/`. The files in that folder are instructions/placeholders only. Export the actual ChatGPT conversation(s) and put the original export files in `prompts/`. Do not submit a summary as if it were the full history.

## Screenshots

Add genuine screenshots of the running application here after starting it locally. Do not use mock screenshots.
