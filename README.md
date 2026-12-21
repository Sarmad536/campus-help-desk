# Campus Computer Lab Help Desk

CS-117 Open-Ended Lab. Fictional data only.

## Files
- `index.html`, `style.css`, `logo.png` - help desk page
- `devices_raw.csv`, `devices_clean.csv`, `clean.py`, `devices.db`, `queries.sql` - device records
- `backup_estimator.py` - backup size/time estimator
- `report.md` - lab report

## Run
- Web page: `python -m http.server 8000`, then open http://localhost:8000
- Estimator: `python backup_estimator.py`
- Queries: open `devices.db` in DB Browser for SQLite, run `queries.sql`
