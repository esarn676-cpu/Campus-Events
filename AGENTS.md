
# Campus Events - AI Coding Instructions

## Project Overview
Build a university event registration system named Campus Events.

## Technology Stack
- Backend: Python and Django
- Frontend: HTML, CSS, Bootstrap
- Database: SQLite for local development
- Testing: Django Test Framework
- CI/CD: GitHub Actions

## Architecture
Use Django's MVC-style architecture (MTV).

Separate the project into the following layers:

- Models: Database entities and relationships.
- Views: Handle HTTP requests and responses.
- Templates: Display the user interface.
- Services: Contain all business rules.
- Tests: Verify application behavior.

## Main Applications
- accounts: User authentication and roles.
- events: Event management.
- registrations: Event registration and waiting lists.

## User Roles
Each user must have exactly one role:
- Student
- Organizer
- Admin

## Business Rules
All business rules R1-R7 must be implemented in the services layer.

- R1: Confirmed registrations must never exceed event capacity.
- R2: New registrations go to the end of the waiting list when capacity is full.
- R3: The first waiting-list user is automatically promoted when a confirmed registration is cancelled.
- R4: Duplicate registrations are forbidden.
- R5: Registration and cancellation are forbidden after an event starts.
- R6: Event capacity cannot be reduced below the number of confirmed registrations.
- R7: Cancelled events must disappear from public listings but remain visible in My Events.

## Security
- Enforce role-based access control on the server side.
- Organizers can only edit or cancel their own events.
- Never expose secrets or passwords in source code.
- Validate all user input.

## Database Rules
- Do not perform business operations directly in views.
- Use services for registration and cancellation.
- Use database transactions for sensitive operations.
- Prevent duplicate registrations using database constraints.

## Testing
- Every business rule R1-R7 must have at least one automated test.
- Test authentication and role permissions.
- Test concurrent registration and capacity limits.
- Test automatic waiting-list promotion.

## Coding Standards
- Use clear and descriptive names.
- Keep functions small and readable.
- Avoid unnecessary complexity.
- Add comments for important business logic.
- Do not introduce unnecessary dependencies.

## Documentation
Maintain README.md with installation, execution, testing, and deployment instructions.

Maintain PROMPTS.md with the important AI prompts, generated changes, corrections, and verification steps.

## Important Instructions
- Review existing files before changing them.
- Do not overwrite working code without a reason.
- Do not implement all features in one step.
- Explain important architectural decisions.
- Run relevant tests after code changes.
- Work step by step and explain each implementation stage.
- Ask for clarification before making major architectural changes.
