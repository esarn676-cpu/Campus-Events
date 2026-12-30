# Campus Events

A university event management and registration system built with Python and Django.

## 1. Project Overview

Campus Events is a web-based application that allows students to discover university events and register for them.

Organizers can create, edit, cancel, and manage their events. The system also supports registration capacity limits and automatic waiting-list management.

## 2. Technologies

- Python
- Django
- SQLite
- HTML
- CSS
- Django Test Framework
- GitHub Actions

## 3. User Roles

The system supports three user roles:

- **Student:** Browse events, register for events, cancel registrations, and view personal registrations.
- **Organizer:** Create, edit, cancel, and manage personal events and view participants.
- **Admin:** Manage users and application data through the administration interface.

## 4. Main Features

### Authentication
- User registration
- User login and logout
- Role-based access control

### Event Management
- Create events
- Edit events
- Cancel events
- View event details
- Manage event participants

### Registration Management
- Register for events
- Cancel registrations
- Automatic waiting-list promotion
- Prevent duplicate registrations
- Enforce event capacity

### Search and Filtering
- Search events by title, description, and location
- Filter events by category

## 5. Business Rules

The application implements the following business rules:

- **R1:** Confirmed registrations must not exceed event capacity.
- **R2:** New registrations are added to the waiting list when capacity is full.
- **R3:** The first waiting-list user is automatically promoted when a confirmed registration is cancelled.
- **R4:** Duplicate registrations are not allowed.
- **R5:** Registration and cancellation are not allowed after an event starts.
- **R6:** Event capacity cannot be reduced below the number of confirmed registrations.
- **R7:** Cancelled events are removed from public listings but remain visible in users' personal event lists.

## 6. Project Structure

```text
Campus-Events/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── events/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── services.py
│   ├── tests.py
│   └── templates/
│
├── registrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── services/
│   │   └── registration_service.py
│   └── tests.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── AGENTS.md
├── README.md
├── manage.py
└── db.sqlite3
```

## 7. Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Campus-Events
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install Django:

```bash
pip install django
```

Apply database migrations:

```bash
python manage.py migrate
```

## 8. Running the Application

Start the development server:

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

## 9. Running Tests

Run all automated tests:

```bash
python manage.py test
```

Run event tests:

```bash
python manage.py test events
```

Run registration tests:

```bash
python manage.py test registrations
```

Check the Django project:

```bash
python manage.py check
```

## 10. Database

SQLite is used as the default database for local development.

Django migrations are used to manage database schema changes.

## 11. Security

- Passwords are managed by Django authentication.
- Role-based permissions are checked on the server side.
- Organizers can only manage their own events.
- Database transactions protect sensitive registration operations.
- Database constraints prevent duplicate registrations.

## 12. Development Status

The project is under development.

Implemented features include authentication, role management, event management, registration, waiting lists, participant management, search, filtering, and automated tests.

Future improvements include expanded administrative features, continuous integration, and deployment documentation.

## 13. License

This project was developed for academic purposes.