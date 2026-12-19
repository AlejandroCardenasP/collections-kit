# Collections Kit

A small, dependency-free Python tool that helps small merchants keep track of unpaid invoices and prepare payment reminders.

> **Status: work in progress (v0.1 in development).** All sample data in this repository is **fictitious demo data**. Names, emails and amounts are invented and do not refer to real people or businesses.

## Problem

Small merchants and independent professionals usually track who owes them money in a notebook, a spreadsheet or a chat history. Invoices go overdue unnoticed, reminders are written from scratch each time (or never sent), and there is no quick way to see the total outstanding.

## Solution

Collections Kit turns a plain CSV of invoices into a small, local system:

1. **Import** invoices from a CSV file.
2. **Store** them in a local SQLite database.
3. **List** which ones are overdue and by how many days.
4. **Generate** a reminder email text for each overdue customer (text/draft only; nothing is sent automatically).
5. **Report** a simple summary of outstanding amounts.

Everything runs locally with the Python standard library. No accounts, no cloud, no paid services.

## Result

What works today:

- [x] Read invoices from CSV and list overdue ones (`src/check_invoices.py`)
- [ ] SQLite storage
- [ ] Reminder email drafts
- [ ] Summary report
- [ ] Automated tests

Progress is tracked in [docs/SCOPE.md](docs/SCOPE.md). No performance or business results are claimed: this is a demo project.

## Quick start

Requires Python 3.10+.

```bash
python src/check_invoices.py
```

Use a fixed reference date to get reproducible output with the demo data:

```bash
python src/check_invoices.py --today 2026-12-19
```

Expected output (demo data, reference date 2026-12-19):

```
Reference date: 2026-12-19
Invoices loaded: 10
Overdue: 6

D-0001  Panadería La Espiga (DEMO)          48500.00 ARS  60 days overdue
...
```

## Project structure

```
collections-kit/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── sample_invoices.csv   # fictitious demo data
├── src/
│   └── check_invoices.py     # first script
├── tests/                    # added in week 6
└── docs/
    └── SCOPE.md              # scope, plan and milestones
```

## CSV format

| column | example | notes |
|---|---|---|
| invoice_id | D-0001 | unique |
| customer_name | Panadería La Espiga (DEMO) | |
| customer_email | demo-espiga@example.com | |
| issue_date | 2026-10-05 | YYYY-MM-DD |
| due_date | 2026-10-20 | YYYY-MM-DD |
| amount | 48500.00 | |
| currency | ARS | |
| status | pending / paid | |

## Privacy

Do not commit real customer data. The `.gitignore` excludes local databases, generated output and any CSV that is not named `sample_*.csv`.

## License

To be defined (MIT planned).
