# CS-117 Open-Ended Lab Report - Campus Computer Lab Help Desk

## 1. Design and why
- One static HTML page + one stylesheet: simplest thing that works, no backend needed.
- CSV cleaned with a small Python script so the steps are repeatable.
- SQLite: one file, no server, fine for a small lab inventory.
- Estimator is a plain command-line script (loops + if statements).

## 2. 200 and 404 requests
The Network tab shows 200 OK for index.html, style.css and logo.png, and 404 Not Found for missing-banner.png (deliberate).

<img src="IMG20261221160512(1).jpg" width="600" alt="Network tab showing 200 and 404">

**Why 404 does not mean the server is down:** a 404 is a reply from the server. The server is running and answered, saying "I have no file at that address". A down server gives no reply at all (connection refused / timeout).

## 3. Data cleaning decisions
| Problem | Decision | Why |
|---|---|---|
| `" desktop "` extra spaces | trim spaces | spaces make "Desktop" and " desktop " look different to SQL |
| `desktop`, `LAPTOP`, `printer`, `active` | Title Case everywhere | one spelling per value so GROUP BY / WHERE match |
| D203 appears twice | keep first row, drop the repeat | device_id must be unique; the first row is complete |
| Blank status on repeated D203 row | removed with the duplicate; script fills any other blank with `Unknown` | the kept row already says Repair, so no guess needed |

Query results (from `devices.db`):
- Q1 devices needing repair: D203 Printer (Lab A), D206 Desktop (Bilal)
- Q2 count by type: Laptop 2, Desktop 2, Router 1, Printer 1
- Q3 active devices assigned to a person: D201 Ali, D202 Sara, D204 Hina

## 4. Program test cases
| Test | Input | Predicted | Actual |
|---|---|---|---|
| Normal | 3 files: 500, 1500, 2048 MB; 10 GB; 100 Mbps; 1 copy | total 4048 MB = 3.953 GB; fits; time = 4048x8/100 = 323.8 s | same |
| Invalid | file size 0, -5, abc, then 100 and 200; 1 GB; 50 Mbps; 2 copies | rejects 0 and -5 ("greater than zero"), rejects abc ("type a number"); total 300 MB; needs 0.586 GB, fits; time = 600x8/50 = 96 s | same |

Own feature: number of backup copies (multiplies storage and time) and a low-space warning when under 10% of storage would remain.

## 5. Cloud and virtual machine plan
| Item | Where | Service model |
|---|---|---|
| Device CSV/DB working copy, index.html source | Local (fast, no internet needed) | n/a |
| Backup copy of records | Cloud storage (e.g. Google Drive / OneDrive) | SaaS |
| Code and report | GitHub | SaaS |
| Optional hosted help desk page | Platform that deploys from GitHub (e.g. GitHub Pages) | PaaS |
| Linux practice / testing tools | VM (VirtualBox locally, or a cloud VM) | IaaS (if a cloud VM) |

Sharing exercise: I uploaded a fictional file (lab_test_file.txt) to Google Drive and shared it with my second account as Viewer (view-only). Then I removed the access.

<img src="IMG20261221193215.jpg" width="500" alt="Shared as Viewer">
<img src="IMG20261221193946.jpg" width="500" alt="Access removed">

| Risk | Reduction |
|---|---|
| Wrong sharing settings expose records | view-only links, specific people only, review sharing regularly |
| Cloud account hacked | strong unique password + two-factor login |
| Data lost or deleted | keep local copy + cloud backup (two places) |

## 6. One problem I faced
At first my help desk page loaded without any styling and the logo was missing. In the Network tab I could see that style.css and logo.png were not found. I had copied only two files into my Linux folder, so the server had nothing to send. I fixed it by copying the full project into the folder and restarting the server. Next time I would run ls to check all files before testing.
