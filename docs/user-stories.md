
# FoodShare - User Stories and Acceptance Criteria

## 1. Introduction

User stories describe the requirements of FoodShare
from the perspective of its intended users.

Each user story is linked to functional requirements
and includes measurable acceptance criteria.

## 2. User Roles

- Business: Donates surplus food and manages collections.
- Collector: Reserves and collects available food.
- Administrator: Manages users and monitors the system.

## 3. Authentication User Stories

### US01 - Account Registration

As a business or collector, I want to register an
account so that I can access the platform.

Priority: Must
Requirements: FR01, FR03

Acceptance Criteria:
- Valid registration details create a new account.
- Duplicate email addresses are rejected.
- Missing or invalid details display an error.
- Passwords are stored securely using hashing.
- Public registration cannot create an admin account.

### US02 - User Login

As a registered user, I want to log in securely
so that I can access my dashboard.

Priority: Must
Requirements: FR02, FR03

Acceptance Criteria:
- Valid credentials allow access.
- Invalid credentials display an error.
- Users are directed to their role-specific dashboard.
- Logging out terminates the authenticated session.
- Unauthorised dashboard access is rejected.

## 4. Business User Stories

### US03 - Create Food Listing

As a business, I want to publish surplus food
so that collectors can reserve it.

Priority: Must
Requirements: FR04, FR06, FR16

Acceptance Criteria:
- Required food details must be provided.
- Food quantity must be greater than zero.
- Allergen information must be provided.
- Collection start time must precede the end time.
- Collection end time must not exceed expiry time.
- Expired food listings cannot be created.
- Valid listings are saved and displayed as available.

### US04 - Manage Food Listings

As a business, I want to edit or remove my available
food listings so that information remains accurate.

Priority: Must
Requirements: FR05, FR18

Acceptance Criteria:
- Businesses can view their own listings.
- Available listings can be edited or removed.
- Businesses cannot modify another business's listings.
- Reserved or collected listings cannot be removed
  through the ordinary listing management function.

### US05 - Confirm Food Collection

As a business, I want to confirm food collection
so that completed donations can be recorded.

Priority: Must
Requirements: FR12, FR18

Acceptance Criteria:
- Only the listing owner can confirm collection.
- A valid active reservation must exist.
- Collection must occur within the permitted window.
- Expired food cannot be marked as collected.
- Successful confirmation updates the listing status.
- A completed collection cannot be confirmed twice.

## 5. Collector User Stories

### US06 - Browse Available Food

As a collector, I want to browse surplus food
so that I can find suitable donations.

Priority: Must
Requirements: FR06, FR07, FR18

Acceptance Criteria:
- Available and eligible listings are displayed.
- Food quantity and allergen details are visible.
- Collection location and times are displayed.
- Expired and reserved listings are excluded from
  the available food results.

### US07 - Reserve Food

As a collector, I want to reserve surplus food
so that I can collect it during the collection window.

Priority: Must
Requirements: FR08, FR09, FR10

Acceptance Criteria:
- An authenticated collector can reserve available food.
- Expired listings cannot be reserved.
- A listing can have only one active reservation.
- Simultaneous requests cannot create duplicate
  active reservations.
- A successful reservation updates the listing status.
- The collector receives a reservation confirmation.

### US08 - Manage Reservations

As a collector, I want to view and cancel my
reservations so that I can manage my collections.

Priority: Must
Requirements: FR11

Acceptance Criteria:
- Collectors can view their own reservations.
- Collectors can cancel eligible active reservations.
- Cancelled reservations cannot be collected.
- Eligible cancelled listings become available again.
- Users cannot cancel another collector's reservation.

### US09 - Search and Filter Food

As a collector, I want to search and filter listings
so that I can find suitable food more easily.

Priority: Should
Requirements: FR17

Acceptance Criteria:
- Users can search listings by food name.
- Search results match the entered search term.
- No matching results display an appropriate message.
- Expired or unavailable listings remain excluded.

## 6. Administrator User Stories

### US10 - Manage Users

As an administrator, I want to manage user accounts
so that inappropriate system access can be controlled.

Priority: Must
Requirements: FR03, FR15

Acceptance Criteria:
- Administrators can view registered users.
- Administrators can deactivate user accounts.
- Deactivated users cannot access protected functions.
- Non-admin users cannot access user management.

### US11 - Monitor Food Listings

As an administrator, I want to monitor food listings
so that inappropriate listings can be removed.

Priority: Must
Requirements: FR15, FR18

Acceptance Criteria:
- Administrators can view all food listings.
- Listing statuses are displayed.
- Administrators can remove inappropriate listings.
- Removing a reserved listing cancels its active
  reservation and prevents further collection.
- Non-admin users cannot access admin functions.

## 7. Additional User Stories

### US12 - Receive Notifications

As a business or collector, I want to receive
notifications so that I can track reservation updates.

Priority: Should
Requirements: FR13

Acceptance Criteria:
- Successful reservations generate notifications.
- Cancellations generate notifications.
- Completed collections generate notifications.
- Users can view only their own notifications.

### US13 - View Impact Statistics

As a business or administrator, I want to view
redistribution statistics so that I can understand
the platform's contribution to reducing food waste.

Priority: Should
Requirements: FR14

Acceptance Criteria:
- Statistics display completed collection counts.
- Redistributed quantities are calculated using
  completed collections and consistent quantity units.
- Cancelled and expired reservations are excluded.
- Businesses see their own redistribution statistics.
- Administrators can view system-wide statistics.

## 8. Requirements Traceability

| User Story | Functional Requirements | Priority |
|---|---|---|
| US01 | FR01, FR03 | Must |
| US02 | FR02, FR03 | Must |
| US03 | FR04, FR06, FR16 | Must |
| US04 | FR05, FR18 | Must |
| US05 | FR12, FR18 | Must |
| US06 | FR06, FR07, FR18 | Must |
| US07 | FR08, FR09, FR10 | Must |
| US08 | FR11 | Must |
| US09 | FR17 | Should |
| US10 | FR03, FR15 | Must |
| US11 | FR15, FR18 | Must |
| US12 | FR13 | Should |
| US13 | FR14 | Should |

## 9. Document Status

Version: 1.0
Status: Proposed user stories pending team review.

