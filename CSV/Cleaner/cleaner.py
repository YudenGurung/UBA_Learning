import csv
fields = ["name", "email", "city"]
with open("contacts_raw.csv") as rf:
    reader = csv.DictReader(rf)
    with open("contacts_clean.csv", "w", newline="") as wf:
        writer = csv.DictWriter(wf, fieldnames=fields)
        writer.writeheader()
        for row in reader:
            row["name"] = row["name"].strip().title()
            row["email"] = row["email"].strip().lower()
            row["city"] = row["city"].strip().title()
            writer.writerow(row)