# Train Denver Connect — Week 1 Discovery

## Project overview

Train Denver Connect is a Django web application for coordinating fitness programs, training sessions, workouts, attendance, and member progress between members, coaches, and administrators.

## Requirements and workflows

### Member

- Register, sign in, and manage a profile.
- Browse fitness programs and program details.
- Browse sessions, reserve a place, and review bookings. Cancellation rules remain to be confirmed.
- View assigned workout plans.
- Review attendance history and progress information shared by a coach.

### Coach

- Sign in and view assigned members and sessions.
- Create and update training sessions and workout plans for assigned members.
- Record or review attendance.
- Review and update member progress using agreed tracking measures.

### Administrator

- Manage member and coach accounts.
- Create and maintain fitness programs and training schedules.
- Oversee reservations and attendance and access agreed operational summaries.

### Functional requirements

1. Authentication and authorization restrict each role to permitted records and actions.
2. Programs include enough information to support a booking decision.
3. Reservations respect session availability and prevent over-capacity or duplicate active bookings.
4. Coaches associate workouts, attendance, and progress updates with the appropriate member/session.
5. Members see only their own private bookings, workouts, attendance, and progress.
6. Administrators maintain members, coaches, programs, and schedules.
7. Forms validate input and give useful success/error feedback.

### Quality and technology requirements

- Responsive, accessible UI using HTML5, CSS3, JavaScript, and Bootstrap as the proposed design choice.
- Python 3.x and Django; SQLite is the specified development/testing database. Confirm production database and hosting before release.
- Django REST Framework is listed in the technology brief. Plan candidate resources for a limited first release integration, subject to confirmation of consumers and scope. Authentication, permissions, versioning, and endpoint contracts require design. See [planning decisions](planning_decisions.md).
- Protect personal fitness data through authentication, authorization, and data minimization. Agree which progress measures are collected and who can see them.
- Keep the application modular and document setup and operational steps.

### Acceptance criteria

- The three roles, their workflows, and data access boundaries are reviewed and agreed.
- Members can discover programs, reserve sessions, view assigned workouts, and review attendance.
- Coaches can manage sessions and workout plans and review/update member progress.
- Administrators can manage members, coaches, programs, and schedules.
- Booking capacity, cancellation, attendance, and progress rules are defined.
- Client review/sign-off is recorded. This is a draft pending review; no client approval is assumed.

## Kickoff and development plan

### Kickoff agenda and inputs

Review objectives, user roles, modules, scope, assumptions, acceptance criteria, development sequence, and review cadence. Confirm client contact/reviewer, target delivery date, design/branding references, sample data, hosting, and external-service access. Record decisions, owners, and open questions in meeting notes. An internal planning kickoff/review against the supplied brief was completed in this chat on 2026-12-18; this is not a client/stakeholder meeting or sign-off. See [status.md](status.md) for the record and remaining client actions.

### Proposed weekly milestones

| Week | Work | Review output |
|---|---|---|
| 1 | Discovery: requirements, kickoff, sitemap, modules | Requirements reviewed; decisions and open questions recorded |
| 2 | UX and data design | Wireframes, role permissions, data model/ERD, approved navigation |
| 3 | Django foundation | Configuration, authentication, role model, initial migrations |
| 4 | Member workflows | Program browsing, reservations, workout viewing, attendance views |
| 5 | Coach workflows | Session/workout management, attendance, progress updates |
| 6 | Administration | Member, coach, program, schedule, and operational management |
| 7 | Integration | Approved API work if in scope; integration review |
| 8 | Release preparation | Acceptance review, defect resolution, deployment/handover notes |

At each milestone, demonstrate agreed workflows, review acceptance criteria with the client or mentor, record feedback and scope changes, and adjust dates as needed. Week numbers are a proposed sequence, not confirmed calendar dates.

### Client questions to resolve

1. What are session capacity, cancellation, waitlist, and no-show rules?
2. Do members select coaches, or are coaches assigned by an administrator?
3. Which fields define a workout, and which progress measures may be recorded and by whom?
4. Which notifications are needed (email, SMS, in-app) and for which events?
5. Are payments or membership billing in scope?
6. Is a mobile app or third-party integration expected?
7. Are APIs required for the first release? If so, who consumes them and how will they authenticate?
8. Does the proposed Bootstrap choice fit the design reference or brand guide?
9. What are the target hosting environment, production database, and delivery date?

### Week 1 completion

- [ ] Requirements reviewed and approved by client.
- [x] Internal planning kickoff and review against supplied brief recorded.
- [ ] Client/stakeholder kickoff held; attendees, decisions, owners, and open questions recorded.
- [x] Draft sitemap and role module inventory prepared.
- [x] Proposed booking, workout, progress, API, and UI decisions documented in [planning_decisions.md](planning_decisions.md).
- [ ] Client confirms API scope, proposed rules, and target dates before design.

## Sitemap

```text
Public
├── Home
├── About
├── Programs → Program detail
├── Sign in
└── Member registration

Authenticated (role-specific landing page)
├── Member
│   ├── Dashboard and profile
│   ├── Browse programs → Program detail
│   ├── Sessions → Reserve → My bookings
│   ├── My workouts
│   ├── Attendance history
│   └── Progress
├── Coach
│   ├── Dashboard
│   ├── Assigned members → Member details/progress
│   ├── Training sessions
│   ├── Workout plans
│   └── Attendance
└── Administrator
    ├── Dashboard
    ├── Members and coaches
    ├── Fitness programs
    ├── Training schedules
    ├── Bookings and attendance overview
    └── Reports/settings (scope to confirm)

Django administration: /admin/ (staff/superuser access)
```

The sitemap describes planned destinations. The public homepage and Django administration are available now. The remaining routes are design decisions.

## Module inventory

| Area | Module | Main responsibilities |
|---|---|---|
| Public | Home and program catalog | Explain service; browse programs and details |
| Accounts | Authentication and roles | Registration, login/logout, role-aware and profile access |
| Member | Dashboard and profile | Personal summary and profile |
| Member | Programs and bookings | Discover programs; reserve/review sessions |
| Member | Workouts | Read assigned workout plans |
| Member | Attendance and progress | Review own history and coach-shared progress |
| Coach | Dashboard and members | View assigned members within access rules |
| Coach | Sessions and workouts | Manage sessions and assigned workout plans |
| Coach | Attendance and progress | Record attendance and update agreed measures |
| Administrator | User management | Maintain member and coach accounts |
| Administrator | Programs and schedules | Maintain programs and training schedules |
| Administrator | Oversight | Review bookings/attendance and agreed reports |
| Platform | API (conditional) | DRF endpoints only after scope, consumers, and contracts are approved |

## Existing project structure and next steps

The repository contains registered Django apps `core`, `accounts`, `members`, `coaches`, `programs`, `bookings`, `training_sessions`, `workouts`, `attendance`, `progress`, and `dashboard`, plus the `config` project package. The homepage and Django admin are configured. The remaining module URLs are scaffolding. Before Week 2/3, review the proposed Bootstrap choice, role permissions, booking and progress rules, and API scope with the client. App responsibilities are in [module_list.md](module_list.md).

## Run the current project

From the project folder in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the homepage or http://127.0.0.1:8000/admin/ for administration. The file to run is `manage.py`; project settings are in `config/settings.py`. Install dependencies from `requirements.txt` and create an admin account with `python manage.py createsuperuser` if needed. The development server and development secret key are not suitable for production.
