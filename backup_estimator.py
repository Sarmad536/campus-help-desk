"""Backup estimator - CS-117 Open-Ended Lab.
1 GB = 1024 MB. Time (seconds) = (total MB * 8) / speed (Mbps).
Own feature: multiple backup copies + low-space warning.
"""

def ask_positive_number(prompt, as_int=False):
    """Keep asking until the user types a number greater than zero."""
    while True:
        text = input(prompt)
        try:
            value = int(text) if as_int else float(text)
        except ValueError:
            print("  Please type a number.")
            continue
        if value <= 0:
            print("  Value must be greater than zero.")
            continue
        return value

num_files = ask_positive_number("Number of files: ", as_int=True)

total_mb = 0.0
for i in range(1, num_files + 1):
    total_mb += ask_positive_number(f"Size of file {i} (MB): ")

storage_gb = ask_positive_number("Available storage (GB): ")
speed_mbps = ask_positive_number("Upload speed (Mbps): ")
copies = ask_positive_number("Number of backup copies: ", as_int=True)

total_gb = total_mb / 1024
needed_gb = total_gb * copies
seconds = (total_mb * 8 * copies) / speed_mbps

print(f"\nTotal size: {total_mb:.2f} MB ({total_gb:.3f} GB)")
print(f"Storage needed for {copies} copy/copies: {needed_gb:.3f} GB")

if needed_gb <= storage_gb:
    print("Result: the backup FITS.")
    left = storage_gb - needed_gb
    if left < 0.10 * storage_gb:          # own feature: low-space warning
        print(f"WARNING: only {left:.3f} GB would be left (under 10% of storage).")
else:
    print(f"Result: the backup does NOT fit. Short by {needed_gb - storage_gb:.3f} GB.")

print(f"Estimated time: {seconds:.1f} seconds ({seconds/60:.1f} minutes)")
print(f"Estimated time in hours: {seconds/3600:.3f} h")
