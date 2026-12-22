# Week 1 Planning Decisions

## Decision status

The following defaults are the project team's proposals for design. They make the next milestone actionable. The client or mentor has not yet approved them. Record changes in the kickoff record before implementation.

| Topic | Proposed decision | Review owner and timing |
|---|---|---|
| Interface | Use Bootstrap for responsive layouts, forms, navigation, and accessible controls. | Project team proposes; client/mentor reviews branding in Week 1 or 2. |
| Booking capacity | Each session has an administrator or coach configured positive capacity. A member can hold one active booking per session. Reject bookings when full. | Client/mentor reviews before Week 2 design. |
| Cancellation | Members may cancel up to 12 hours before a session. Later changes require staff handling. No waitlist in the first release. | Client/mentor reviews before Week 2 design. |
| Coach assignment | Administrators assign coaches to sessions. Coaches manage only their assigned sessions and members. | Client/mentor reviews before Week 2 permissions design. |
| Workouts | Coaches create plans with title, instructions, exercises, sets, repetitions or duration, and optional notes. Assign a plan to a member; members read their own plans. | Client/mentor reviews before Week 2 data design. |
| Attendance | Coaches mark booked members present, absent, or excused after a session. Members see their own history. Administrators can review records. | Client/mentor reviews before Week 2 data design. |
| Progress | Coaches record dated notes and optional exercise sets, repetitions, and load with units. Members see their own shared entries. Avoid collecting medical information in the first release. | Client/mentor reviews before Week 2 data design. |
| APIs | Plan DRF for a limited first release integration if the client confirms consumers. Candidate resources are programs, sessions, bookings, workouts, attendance, and progress. Define authentication and permissions before implementation in Week 7. No API development is scheduled in Week 1. | Client/mentor confirms consumers and scope in Week 1; project team designs contracts in Week 2/3. |
| Other scope | Payments, SMS, a mobile app, and external integrations are outside the proposed first release unless the client adds them. | Client/mentor reviews at kickoff. |
| Delivery | Eight weeks from an agreed start date. Review each milestone weekly. Calendar dates depend on the agreed start date and availability. | Client/mentor and project team agree at kickoff. |

## Booking acceptance examples

- A member can reserve an available session once.
- A second active booking for the same member and session is rejected.
- When the last place is reserved, further attempts are rejected even if requests arrive together.
- A cancellation before the cutoff releases the place. A late cancellation directs the member to staff.

## API design boundary

If the client confirms API scope, specify routes, request and response fields, status codes, authentication, and object permissions before coding. Members may access their own records, coaches their assignments, and administrators records permitted by their role. The candidate resources above are planning inputs and have no implemented endpoints.
