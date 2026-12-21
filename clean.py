import csv
seen = set()
rows = []
with open("devices_raw.csv", newline="") as f:
    for r in csv.DictReader(f):
        r = {k: v.strip() for k, v in r.items()}            # fix spaces
        r["device_type"] = r["device_type"].title()          # fix capitals
        r["status"] = r["status"].title()
        if r["device_id"] in seen:                           # drop repeated ID
            continue
        seen.add(r["device_id"])
        if r["status"] == "":
            r["status"] = "Unknown"                          # fill missing value
        rows.append(r)
with open("devices_clean.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["device_id","device_type","status","assigned_to"])
    w.writeheader(); w.writerows(rows)
