# Django Setup Test Report

## Scope

This report covers the current setup milestone. The homepage and Django administration are available. Fitness workflows and API endpoints remain future work, so their forms and permissions cannot be tested yet.

## Results

| Check | Result |
|---|---|
| Django system check | Passed with no issues |
| Migration check | No pending model changes |
| Automated Django suite | 14 tests passed |
| Homepage and shared layout | Rendered successfully |
| Navigation and static assets | Public login, home, section links, CSS, JavaScript and images checked |
| Public login and logout | Valid login, invalid and missing fields, CSRF, logout, and external redirect protection checked |
| Admin navigation | Administration link is visible only to staff after login |
| Admin login | Valid staff login succeeds and stores a session in SQLite |
| Invalid or missing login fields | Rejected with form errors |
| Access restrictions | Anonymous and nonstaff users cannot enter admin, and staff without user permissions cannot manage users |
| CSRF | Login POST without a CSRF token is rejected |
| Desktop browser, 1440 by 900 | Layout inspected, navigation and illustration visible |
| Mobile browser, 390 by 844 | Layout inspected, no horizontal overflow, menu opens |

The browser check used local Chrome with external requests blocked. The local stylesheet provides the layout when the Bootstrap CDN is unavailable.

## Fixes

- Added a site icon to resolve the browser's missing icon request.
- Adjusted the headline size and mobile illustration spacing to improve layout and prevent clipping.
- Added Escape key support for the mobile menu.
- Added regression tests for login validation, access permissions, session persistence, links, and assets.

## Run again

```powershell
.\venv\Scripts\python.exe manage.py check
.\venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\venv\Scripts\python.exe manage.py test
```

No blocking issues remain in the tested setup features.
