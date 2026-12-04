
# FoodShare - Agile Product Backlog and Sprint Plan

## 1. Product Goal

Develop a secure and user-friendly web application
that connects businesses with collectors and charities
to redistribute surplus food and reduce food waste.

## 2. Agile Development Approach

The project will follow an iterative Agile approach
using a prioritised product backlog, short sprints,
regular progress reviews and continuous testing.

GitHub will be used for version control, task tracking,
collaboration and development evidence.

## 3. Proposed Team Responsibilities

### Member 1 - Group Leader and Backend Developer

- Project planning and requirements engineering.
- System architecture and database design.
- Flask application development.
- Authentication and role-based access control.
- Food listing and reservation logic.
- System integration.

### Member 2 - Frontend Developer

- User interface design.
- Responsive HTML, CSS and Bootstrap pages.
- Business and collector dashboards.
- Forms and navigation.
- Accessibility and frontend testing.

### Member 3 - Developer and Testing Lead

- Administrator functionality.
- Notifications and impact statistics.
- Automated software testing.
- Bug reporting and code reviews.
- Testing documentation.

All members will contribute to documentation,
testing, collaboration and the final presentation.

## 4. Product Backlog

| ID | Task | User Story | Priority | Owner | Estimate | Dependency | Status |
|---|---|---|---|---|---|---|---|
| PB01 | Project scope | N/A | Must | Member 1 | 1 hour | None | Drafted |
| PB02 | System requirements | N/A | Must | Member 1 | 2 hours | PB01 | Drafted |
| PB03 | User stories | N/A | Must | Member 1 | 2 hours | PB02 | Drafted |
| PB04 | Agile planning | N/A | Must | Member 1 | 1 hour | PB03 | In progress |
| PB05 | UML and architecture | N/A | Must | Member 1 | 4 hours | PB02 | To do |
| PB06 | Flask and database setup | N/A | Must | Member 1 | 2 hours | PB05 | To do |
| PB07 | Registration and login | US01, US02 | Must | Member 1 | 4 hours | PB06 | To do |
| PB08 | Role-based permissions | US02 | Must | Member 1 | 2 hours | PB07 | To do |
| PB09 | Create and manage listings | US03, US04 | Must | Member 1 | 4 hours | PB08 | To do |
| PB10 | Browse food listings | US06 | Must | Member 1 | 2 hours | PB09 | To do |
| PB11 | Reservation and expiry logic | US07, US08 | Must | Member 1 | 5 hours | PB09 | To do |
| PB12 | Collection confirmation | US05 | Must | Member 1 | 2 hours | PB11 | To do |
| PB13 | Interface and navigation | US01, US02 | Must | Member 2 | 3 hours | PB05 | To do |
| PB14 | Business dashboard | US03, US04, US05 | Must | Member 2 | 4 hours | PB13 | To do |
| PB15 | Collector dashboard | US06, US07, US08 | Must | Member 2 | 4 hours | PB13 | To do |
| PB16 | Responsive design and accessibility | N/A | Must | Member 2 | 3 hours | PB14, PB15 | To do |
| PB17 | Search and filtering | US09 | Should | Member 2 | 2 hours | PB10 | To do |
| PB18 | Administrator functionality | US10, US11 | Must | Member 3 | 4 hours | PB08, PB11 | To do |
| PB19 | In-app notifications | US12 | Should | Member 3 | 3 hours | PB11, PB12 | To do |
| PB20 | Impact statistics | US13 | Should | Member 3 | 3 hours | PB12 | To do |
| PB21 | Automated software testing | All | Must | Member 3 | 5 hours | Core features | To do |
| PB22 | Integration and bug fixes | All | Must | All | 4 hours | Core features | To do |
| PB23 | Technical report | N/A | Must | All | 5 hours | Project evidence | To do |
| PB24 | Presentation and demonstration | N/A | Must | All | 3 hours | PB22 | To do |

## 5. Sprint Planning

### Sprint 1 - Foundation and Core Functionality

Planned dates: 4-6 December 2026

Sprint Goal:
Establish the application architecture, database,
authentication and core food redistribution workflow.

Planned Tasks:
- Complete requirements and project planning.
- Create system architecture and UML diagrams.
- Configure Flask and SQLite.
- Implement authentication and role permissions.
- Develop food listings and reservation logic.
- Create the initial user interface.

Expected Deliverable:
A basic working application supporting registration,
login, food listings and reservations.

### Sprint 2 - Integration, Testing and Evaluation

Planned dates: 7-10 December 2026

Sprint Goal:
Complete the essential features, integrate the
application and evaluate its quality.

Planned Tasks:
- Implement collection confirmation.
- Complete user dashboards.
- Develop administrator functionality.
- Implement notifications and impact statistics
  if time permits.
- Perform functional and security testing.
- Resolve identified defects.
- Complete the technical report.
- Prepare the final presentation.

Expected Deliverable:
A tested and documented FoodShare prototype
ready for demonstration.

## 6. GitHub Workflow

- Each member uses their own GitHub account.
- Tasks are recorded as GitHub Issues.
- Feature development takes place on separate branches.
- Commits use meaningful descriptive messages.
- Pull requests are reviewed before merging.
- The main branch should remain stable.
- Testing evidence is recorded throughout development.
- Members must commit their own genuine contributions.

## 7. Definition of Done

A development task is considered complete when:

- Its acceptance criteria are satisfied.
- Relevant tests have been performed.
- Identified defects have been resolved or documented.
- The code has been committed to GitHub.
- Relevant documentation has been updated.
- Peer review has been completed where applicable.

## 8. Progress Monitoring

The team will use the following task statuses:

- To do
- In progress
- In review
- Done

Progress, blockers and changes will be recorded
during development.

## 9. Change Management

Proposed changes will be assessed against:

- Project scope.
- Requirements and user stories.
- System architecture.
- Development time.
- Testing requirements.
- Project risks.

Approved changes will be documented and reflected
in the product backlog.

## 10. Document Status

Version: 1.0
Status: Proposed plan pending team agreement.

Task estimates are planning estimates, not actual
hours worked. Sprint outcomes will be recorded
after the work has been performed.
