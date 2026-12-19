"""First script: read invoices from a CSV and list the overdue ones.

Usage:
    python src/check_invoices.py
    python src/check_invoices.py --file data/sample_invoices.csv --today 2026-12-19

All data in data/sample_invoices.csv is FICTITIOUS demo data.
"""

import argparse
import csv
from datetime import date


def load_invoices(path):
    """Read the CSV and return a list of dicts (one per invoice)."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def find_overdue(invoices, today):
    """Return unpaid invoices whose due date is before `today`."""
    overdue = []
    for inv in invoices:
        due = date.fromisoformat(inv["due_date"])
        if inv["status"] != "paid" and due < today:
            inv["days_overdue"] = (today - due).days
            overdue.append(inv)
    return overdue


def main():
    parser = argparse.ArgumentParser(description="List overdue invoices from a CSV.")
    parser.add_argument("--file", default="data/sample_invoices.csv")
    parser.add_argument(
        "--today",
        default=date.today().isoformat(),
        help="Reference date, YYYY-MM-DD (default: today).",
    )
    args = parser.parse_args()

    today = date.fromisoformat(args.today)
    invoices = load_invoices(args.file)
    overdue = find_overdue(invoices, today)

    print(f"Reference date: {today}")
    print(f"Invoices loaded: {len(invoices)}")
    print(f"Overdue: {len(overdue)}")
    print()
    for inv in sorted(overdue, key=lambda i: -i["days_overdue"]):
        print(
            f"{inv['invoice_id']}  {inv['customer_name']:<34} "
            f"{inv['amount']:>10} {inv['currency']}  "
            f"{inv['days_overdue']} days overdue"
        )


if __name__ == "__main__":
    main()
