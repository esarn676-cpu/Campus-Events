# AI Prompts and Development Log

This document records the important AI-assisted development activities, implementation decisions, corrections, and verification steps for the Campus Events project.

## 1. Project Planning

**Prompt:**

Design a university event management and registration system using Python and Django.

The system must support students, organizers, and administrators. It must include event management, registration, cancellation, waiting lists, and role-based permissions.

**Result:**

The project was divided into three Django applications:

- accounts
- events
- registrations

## 2. Architecture

**Prompt:**

Use a layered Django architecture. Keep database models, HTTP views, templates, and business services separate.

**Result:**

Business operations were placed in service modules, including registration, cancellation, event creation, event updates, and event cancellation.

## 3. User Authentication

**Prompt:**

Implement a custom Django user model with Student, Organizer, and Admin roles.

**Result:**

A custom user model was created with role-based access control.

## 4. Event Management

**Prompt:**

Implement event creation, editing, cancellation, and participant management. Organizers must only manage their own events.

**Result:**

Event services, forms, views, templates, and permission checks were implemented.

## 5. Registration Management

**Prompt:**

Implement registration services with capacity limits, waiting lists, duplicate prevention, and automatic promotion of waiting-list users.

**Result:**

Registration and cancellation logic was implemented using database transactions.

## 6. Business Rules

The following business rules were considered during implementation:

- R1: Confirmed registrations cannot exceed capacity.
- R2: Full events use waiting lists.
- R3: The oldest waiting registration is promoted after cancellation.
- R4: Duplicate registrations are prevented.
- R5: Registration and cancellation close after the event starts.
- R6: Capacity cannot be reduced below confirmed registrations.
- R7: Cancelled events disappear from public listings but remain in personal event lists.

## 7. Search and Filtering

**Prompt:**

Add event search by title, description, and location, and allow filtering by category.

**Result:**

Search and filtering were implemented in the event service and connected to the event list page.

## 8. Testing and Corrections

**Prompt:**

Write automated Django tests for event management, registration, role permissions, capacity limits, and waiting-list behavior.

**Result:**

Automated tests were added for registration and event management.

The following verification commands were used:

```bash
python manage.py check
python manage.py test events
python manage.py test registrations
python manage.py test
```

## 9. Verification Results

The following results were observed during development:

- Django system check completed without issues.
- 10 event tests passed.
- 12 registration tests passed.
- 22 total project tests passed in the latest full test run.
- Latest full test execution completed in approximately 229 seconds.
- Git working tree was clean and the local main branch was synchronized with the GitHub repository.
- GitHub Actions workflow was added, but its execution remained queued and has not yet been verified.

## 10. Development Notes

- Existing working code was reviewed before modifications.
- Changes were implemented incrementally.
- Business logic was kept in service modules.
- Tests were executed after important changes.
- Errors discovered during development were corrected and tested again.
- Git was used for version control.
- The project source code was uploaded to GitHub.

## 11. Future Improvements

- Add more tests for edge cases and concurrent registrations.
- Expand administrative features.
- Verify and troubleshoot GitHub Actions execution.
- Prepare sample data and deployment instructions.