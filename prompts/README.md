# Seatly | Event Ticket Booking System

Seatly is a full-stack event discovery and ticket booking application built with **React** and **Django REST Framework**. It allows users to discover events, book tickets, and manage their bookings through a web interface.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python, Django, Django REST Framework |
| Authentication | JWT |
| Database | SQLite |
| API | REST API |

## Features

- User registration and login.
- JWT-based authentication.
- Browse and search upcoming events.
- Event management for administrators.
- Book tickets for available events.
- Track booking details and booking history.
- Cancel eligible bookings.
- Restore available seats after cancellation.
- Backend validation for booking-related operations.
- Responsive frontend interface.

## Project Structure

```text
Seatly/
├── backend/
│   ├── config/
│   ├── tickets/
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── prompts/
├── Screenshots/
├── README.md
├── TEST_REPORT.md
└── docker-compose.yml
```

## Getting Started

### Prerequisites

- Python 3.12 or later
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Tanmayayy-5/seatly-event-ticket-booking.git
cd seatly-event-ticket-booking
```

### 2. Start the Backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment.

**Windows CMD:**

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the backend server:

```bash
python manage.py runserver
```

Backend runs at:

`http://127.0.0.1:8000/`

Health check:

`http://127.0.0.1:8000/api/health/`

### 3. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:

`http://localhost:5173/`

## Running Tests

### Backend Tests

```bash
cd backend
python manage.py test tickets -v 2
```

### Frontend Production Build

```bash
cd frontend
npm install
npm run build
```

Refer to [TEST_REPORT.md](TEST_REPORT.md) for the actual test execution results.

**Important:** Do not claim that tests pass until they have been executed successfully.

## Screenshots

Screenshots of the application are available in the `Screenshots/` directory.

## AI Usage Disclosure

ChatGPT was used as an AI-assisted development tool during this project.

AI assistance was used for:

- Understanding and breaking down the assessment requirements.
- Planning the application structure.
- Initial code scaffolding and implementation assistance.
- Identifying relevant edge cases and drafting test cases.
- Debugging assistance and documentation.

All AI-generated code should be reviewed, tested, and understood before submission. The developer is responsible for validating the implementation and explaining its design decisions.

## AI Prompt History

The `prompts/` directory is intended to contain the original, unedited AI conversation history used during development.

The actual exported conversation files must be added here before final submission. This README is not a replacement for those conversation records.

## Future Improvements

- Improve automated frontend testing.
- Add pagination for event listings.
- Add email notifications for bookings.
- Improve administrative workflows.
- Add deployment configuration and production security hardening.

## Author

**Tanmay**

GitHub: [Tanmayayy-5](https://github.com/Tanmayayy-5)

## License

This project was developed as part of the Incubyte Event Ticket Booking System assessment.

