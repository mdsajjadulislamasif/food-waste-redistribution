
# FoodShare - Database Design

## 1. Database Overview

FoodShare will use a relational SQLite database
managed through SQLAlchemy.

The database contains four main entities:
Users, Food Listings, Reservations and Notifications.

## 2. Users Table

| Field | Data Type | Constraint |
|---|---|---|
| id | Integer | Primary Key |
| name | String(100) | Required |
| email | String(150) | Unique, Required |
| password_hash | String(255) | Required |
| role | String(20) | business, collector or admin |
| is_active | Boolean | Default True |
| created_at | DateTime | Required |

## 3. Food Listings Table

| Field | Data Type | Constraint |
|---|---|---|
| id | Integer | Primary Key |
| business_id | Integer | Foreign Key: users.id |
| food_name | String(100) | Required |
| description | Text | Required |
| quantity | Integer | Greater than zero |
| allergens | Text | Required |
| collection_location | String(255) | Required |
| collection_start | DateTime | Required |
| collection_end | DateTime | Required |
| expiry_time | DateTime | Required |
| status | String(20) | Required |
| created_at | DateTime | Required |

Listing statuses:
- available
- reserved
- collected
- expired
- removed

Quantity represents individual food items.
Each listing is reserved as one complete batch.

## 4. Reservations Table

| Field | Data Type | Constraint |
|---|---|---|
| id | Integer | Primary Key |
| listing_id | Integer | Foreign Key: food_listings.id |
| collector_id | Integer | Foreign Key: users.id |
| status | String(20) | Required |
| reserved_at | DateTime | Required |
| cancelled_at | DateTime | Optional |
| collected_at | DateTime | Optional |

Reservation statuses:
- active
- cancelled
- completed
- expired

## 5. Notifications Table

| Field | Data Type | Constraint |
|---|---|---|
| id | Integer | Primary Key |
| user_id | Integer | Foreign Key: users.id |
| message | Text | Required |
| is_read | Boolean | Default False |
| created_at | DateTime | Required |

## 6. Entity Relationships

- One business can create many food listings.
- One collector can make many reservations.
- One food listing can have multiple historical
  reservations but only one active reservation.
- One user can receive many notifications.

## 7. Data Integrity Rules

- Email addresses must be unique.
- Foreign key constraints must be enabled.
- Food quantities must be positive integers.
- Collection start must precede collection end.
- Collection end must not exceed food expiry.
- Only one active reservation is permitted per listing.
- A partial unique index will enforce the active
  reservation constraint at database level.
- Reservation and listing updates must occur
  within the same database transaction.
- Expired or ineligible listings cannot be reserved.
- Historical collection records must be preserved.

## 8. Date and Time Management

Date-time values will be stored consistently in UTC.

Collection times will be displayed using the
Europe/London time zone.

Availability will be checked against the current
server time before reservation or collection.

A listing becomes ineligible when its expiry time
or collection end time has been reached.

## 9. Impact Statistics

Impact statistics will be calculated from
completed reservation records and associated
food listing quantities.

Cancelled and expired reservations will be excluded.

A separate statistics table is not required.

## 10. Privacy and Security

- Store password hashes instead of plain passwords.
- Collect only necessary personal information.
- Use fictional data for demonstration.
- Exclude local database files and secrets from GitHub.
- Prevent unauthorised access to private records.
- Preserve historical records using soft removal
  rather than unnecessary permanent deletion.

## 11. Document Status

Version: 1.0
Status: Proposed database design.
