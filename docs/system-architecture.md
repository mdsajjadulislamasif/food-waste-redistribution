
# FoodShare - System Architecture

## 1. Architecture Overview

FoodShare will use a three-layer web application
architecture. The presentation, application and data
layers will have separate responsibilities.

This approach supports maintainability, testing,
security and collaborative development.

## 2. Presentation Layer

Technologies:
- HTML5
- CSS3
- Bootstrap
- JavaScript
- Jinja2 templates

Responsibilities:
- Display user interfaces.
- Provide registration and login forms.
- Display role-specific dashboards.
- Display available food and reservations.
- Present validation messages and notifications.

## 3. Application Layer

Technologies:
- Python
- Flask

Components:

### Authentication
Handles registration, login, logout, password
hashing and role-based access control.

### Food Listing Management
Handles food listing creation, editing, removal
and availability validation.

### Reservation Management
Handles food reservations, cancellation,
expiry validation and duplicate prevention.

### Collection Management
Handles collection confirmation and status updates.

### Administration
Handles account deactivation and listing moderation.

### Notification Management
Creates notifications for reservation,
cancellation and collection events.

### Impact Statistics
Calculates completed collections and
redistributed food quantities.

## 4. Data Layer

Technologies:
- SQLite
- SQLAlchemy

Responsibilities:
- Store user accounts.
- Store surplus food listings.
- Store reservation records.
- Store notifications.
- Maintain relationships and data integrity.
- Support atomic reservation operations.

## 5. Security Design

- Password hashing.
- Server-side input validation.
- Role-based route protection.
- Resource ownership checks.
- CSRF protection for state-changing forms.
- Secure session configuration.
- Database constraints.
- Environment-based secret configuration.
- No public administrator registration.

## 6. Design Justification

Flask provides a lightweight framework suitable
for a small educational web application.

SQLite reduces database setup complexity.
SQLAlchemy provides structured database access.

Bootstrap supports responsive interface design.

Separating application logic from the interface
and database improves maintainability and allows
team members to develop different components.

## 7. Deployment Environment

The initial application will run locally using
Python and Flask.

GitHub will store the source code, documentation
and software testing evidence.

The prototype will use fictional demonstration data.

## 8. Limitations

SQLite is suitable for the planned small prototype,
but a larger production system may require a
database such as PostgreSQL.

The local Flask development server is not intended
for production deployment.

## 9. Document Status

Version: 1.0
Status: Proposed system design.
