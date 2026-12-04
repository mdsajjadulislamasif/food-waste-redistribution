
# FoodShare - Project Risk Register

## 1. Purpose

This document identifies potential risks associated
with the development of FoodShare and defines
strategies to reduce their likelihood and impact.

The group leader will coordinate risk monitoring
throughout the development process.

## 2. Risk Assessment Method

Likelihood:
- 1 = Low
- 2 = Medium
- 3 = High

Impact:
- 1 = Low
- 2 = Medium
- 3 = High

Risk Score = Likelihood x Impact

Risk Classification:
- 1-2: Low
- 3-4: Medium
- 6-9: High

## 3. Risk Register

| ID | Risk | Likelihood | Impact | Score | Mitigation | Proposed Owner | Status |
|---|---|---|---|---|---|---|---|
| R01 | Missing the submission deadline | 3 | 3 | 9 | Prioritise essential features and monitor sprint progress | Member 1 | Open |
| R02 | Unequal team contributions | 3 | 3 | 9 | Assign clear responsibilities and track genuine GitHub contributions | Member 1 | Open |
| R03 | GitHub merge conflicts | 2 | 2 | 4 | Use separate branches and review changes before merging | All | Open |
| R04 | Database errors or data loss | 2 | 3 | 6 | Use database constraints and maintain safe backups | Member 1 | Open |
| R05 | Duplicate food reservations | 2 | 3 | 6 | Use atomic database operations and concurrency testing | Member 1 | Open |
| R06 | Expired food being reserved | 2 | 3 | 6 | Validate expiry and collection times on the server | Member 1 | Open |
| R07 | Unauthorised system access | 2 | 3 | 6 | Implement authentication and server-side role permissions | Member 1 | Open |
| R08 | Exposure of personal information | 2 | 3 | 6 | Minimise personal data and protect passwords and secrets | All | Open |
| R09 | Poor usability or accessibility | 2 | 2 | 4 | Use responsive design, labelled forms and keyboard testing | Member 2 | Open |
| R10 | Insufficient software testing | 2 | 3 | 6 | Create test cases early and record actual test results | Member 3 | Open |
| R11 | Incorrect allergen information | 2 | 3 | 6 | Require allergen declarations and display food safety warnings | All | Open |
| R12 | Unexpected technical problems | 2 | 2 | 4 | Use familiar technologies and test features incrementally | All | Open |
| R13 | Uncontrolled changes to requirements | 2 | 2 | 4 | Review change requests and update the backlog | Member 1 | Open |
| R14 | Application failure during demonstration | 2 | 3 | 6 | Rehearse the demonstration and prepare local test data | All | Open |
| R15 | Inappropriate or undocumented AI use | 2 | 3 | 6 | Review generated material and maintain an AI usage declaration | All | Open |
| R16 | Project scope not approved | 2 | 3 | 6 | Obtain tutor approval before application development | Member 1 | Open |

## 4. Risk Monitoring

The team will review risks during development.

New risks will be added when identified.
Existing risk scores will be updated when necessary.

Risk mitigation will be supported by actual
development, testing and collaboration evidence.

## 5. Contingency Plan

If development time becomes limited, the team will
prioritise the following essential features:

- User authentication and role permissions.
- Food listing creation and management.
- Food browsing and reservations.
- Expiry validation.
- Collection confirmation.
- Basic administrator functionality.

Optional features such as advanced search,
notifications and additional statistics may be
simplified or postponed.

Core security and testing must not be removed
to accommodate optional features.

## 6. Food Safety and Ethical Considerations

FoodShare is an educational software prototype.

Businesses are responsible for providing accurate
food descriptions, allergen information and
appropriate food safety information.

The application will prevent expired listings
from being reserved or collected according to
its defined business rules.

The software cannot independently verify food
quality, storage conditions or allergen accuracy.

Only fictional data will be used during development
and demonstration.

## 7. Document Status

Version: 1.0
Status: Initial proposed risk assessment.

Risk scores and responsibilities are subject to
team review. Mitigation actions have not yet
been verified through implementation or testing.
