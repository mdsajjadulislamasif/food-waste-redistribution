
# FoodShare - System Requirements

## 1. Introduction

This document defines the functional and non-functional
requirements for the FoodShare application. Each requirement
has a unique identifier to support implementation, testing
and requirements traceability.

## 2. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR01 | The system shall allow businesses and collectors to register an account. | Must |
| FR02 | The system shall allow registered users to log in and log out. | Must |
| FR03 | The system shall restrict functionality according to user roles. | Must |
| FR04 | Businesses shall be able to create surplus food listings. | Must |
| FR05 | Businesses shall be able to edit or remove their available food listings. | Must |
| FR06 | Each listing shall contain a food name, description, quantity, allergen information, collection location, expiry time and collection window. | Must |
| FR07 | Collectors shall be able to browse available food listings. | Must |
| FR08 | Collectors shall be able to reserve an available food listing. | Must |
| FR09 | The system shall prevent reservations of expired food listings. | Must |
| FR10 | The system shall prevent duplicate active reservations for the same listing. | Must |
| FR11 | Collectors shall be able to view and cancel their active reservations. | Must |
| FR12 | Businesses shall be able to confirm food collection within the permitted collection window. | Must |
| FR13 | The system shall generate in-app notifications for reservation, cancellation and collection events. | Should |
| FR14 | The system shall calculate redistribution statistics using completed collections. | Should |
| FR15 | Administrators shall be able to view and manage users and food listings. | Must |
| FR16 | The system shall validate required fields, quantities and date-time values before saving listings. | Must |
| FR17 | Collectors shall be able to search or filter available food listings. | Should |
| FR18 | The system shall display the current status of each food listing. | Must |

## 3. Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR01 | Security | Passwords shall be stored using secure password hashing rather than plain text. |
| NFR02 | Access Control | Unauthorised users shall be denied access to restricted routes and other users' private records. |
| NFR03 | Performance | Core pages should load within two seconds in a documented local test environment with 100 sample listings. |
| NFR04 | Usability | Users shall be able to complete core tasks using clearly labelled forms and navigation. |
| NFR05 | Accessibility | Core pages shall support keyboard navigation, labelled inputs and readable colour contrast. |
| NFR06 | Reliability | Reservation operations shall prevent multiple active reservations for the same listing, including simultaneous requests. |
| NFR07 | Data Integrity | The database shall enforce valid relationships between users, listings and reservations. |
| NFR08 | Maintainability | The application shall use modular code with meaningful names and documented setup instructions. |
| NFR09 | Compatibility | Core pages shall function in Microsoft Edge and Google Chrome at desktop and mobile screen sizes. |
| NFR10 | Privacy | The application shall collect only personal information necessary for its core functionality. |
| NFR11 | Error Handling | Invalid user input shall produce understandable error messages without exposing internal system information. |
| NFR12 | Sustainability | Impact statistics shall be calculated from confirmed collections rather than uncompleted reservations. |

## 4. Business Rules

- BR01: Only authorised businesses can create food listings.
- BR02: A business can manage only its own listings.
- BR03: Food quantities must be greater than zero.
- BR04: The collection start time must precede the collection end time.
- BR05: The collection end time must not exceed the food expiry time.
- BR06: Expired food cannot be reserved or collected.
- BR07: Each listing represents one reservable batch of food.
- BR08: A listing can have only one active reservation at a time.
- BR09: A cancelled reservation makes the listing available again only if it remains eligible for collection.
- BR10: Only the listing owner can confirm a valid collection.
- BR11: Impact statistics must exclude cancelled and expired reservations.
- BR12: Public registration must not allow users to assign themselves the administrator role.

## 5. Requirements Prioritisation

The project uses the MoSCoW prioritisation method:

- Must Have: Essential functionality required for the MVP.
- Should Have: Important functionality implemented after core features.
- Could Have: Optional improvements if time permits.
- Won't Have: Features excluded from the current project scope.

## 6. Requirements Validation

Requirements will be reviewed by the development team
and confirmed with the teaching team where necessary.

Each functional requirement will be linked to relevant
user stories, acceptance criteria and software test cases.

## 7. Document Status

Version: 1.0
Status: Proposed requirements, pending review and approval.
