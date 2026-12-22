# Application Modules

The role-based inventory is maintained in the [Week 1 Discovery document](discovery.md#module-inventory). The proposed Django app responsibilities are listed below for design review.

| App | Responsibility |
|---|---|
| `accounts` | Authentication, account roles, and access rules |
| `members` | Member profiles and member dashboard data |
| `coaches` | Coach profiles and assignments. Coaches manage their assigned sessions and workouts through the corresponding modules. |
| `programs` | Fitness program catalog |
| `training_sessions` | Shared session schedules and coach assignments |
| `workouts` | Workout plans and exercises |
| `core` | Public homepage and shared navigation |
| `bookings` | Session reservations, capacity checks, and cancellations |
| `attendance` | Session attendance records and coach updates |
| `progress` | Member progress entries and visibility rules |
| `dashboard` | Role specific summaries and navigation |

The proposed owner of shared session records is `training_sessions`. These apps are registered in Django. The client or mentor should review role responsibilities with the sitemap.
