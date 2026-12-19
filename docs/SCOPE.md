# Scope: Collections Kit v0.1

## 1. Problem

Small merchants and independent professionals lose track of who owes them what. Invoices live in notebooks, spreadsheets and chats; overdue payments are noticed late; reminders are rewritten by hand each time or never sent.

## 2. Who it is for

- Small shops and independent professionals who issue a few dozen invoices per month.
- People comfortable with a spreadsheet, not necessarily with software.
- Input is a CSV exported from a spreadsheet; no accounting system integration is assumed.

## 3. What v0.1 does

1. Imports invoices from a CSV file (validating required columns and date formats).
2. Stores them in a local SQLite database (no duplicates by `invoice_id`).
3. Lists overdue invoices with days overdue, sorted by urgency.
4. Generates a reminder email text per overdue customer, saved as text files (nothing is sent).
5. Prints a simple report: total outstanding, total overdue, count by customer.

## 4. Out of scope (v0.1)

- Sending emails automatically (SMTP/Gmail API).
- Google Sheets integration, web UI, user accounts, multi-user use.
- Payments, payment links, bank reconciliation.
- Tax authority (ARCA) integration or electronic invoicing.
- WhatsApp or any messaging channel.
- Multi-currency conversion, interest calculation.
- Deployment to a server.

These can become later versions (v0.2+) once v0.1 is solid.

## 5. Plan: 8 weeks, 6-8 h/week

Each milestone has a concrete "done" check. Suggested pace: finish the "done" check before moving on.

| Week | Milestone | Done when |
|---|---|---|
| 1 | Environment + repo + first script (Session 1 guide) | Python and Git installed; repo public on GitHub with first commit; `python src/check_invoices.py` prints 6 overdue invoices. |
| 2 | Understand and extend the script | You can explain each function in your own words; you added a `--min-days` option that filters invoices by days overdue; committed separately. |
| 3 | CSV validation | Script rejects a CSV with a missing column or bad date, with a clear message; tested with 2 broken sample files. |
| 4 | SQLite storage | `python src/import_csv.py` creates `collections.db` with an `invoices` table; running it twice does not duplicate rows. |
| 5 | Overdue queries from the database | A query (SQL) returns overdue invoices from the DB and matches the CSV-based result for the demo data. |
| 6 | Reminder drafts + first tests | One `.txt` reminder per overdue customer in `output/`, text in Spanish; at least 3 `pytest` tests pass. |
| 7 | Report | Report shows total outstanding, total overdue and per-customer summary; numbers verified by hand against the demo CSV. |
| 8 | Polish and publish v0.1 | README updated with real output, installation steps verified on a clean folder, tag `v0.1.0` created. |

## 6. Working rules

- Small commits with clear messages (one idea per commit).
- Only fictitious demo data in the repository. Label it as demo.
- No claims of real clients, usage or results in README or docs. If a real pilot happens later, document it with written consent.
- Every week: update the checklist in README.

## 7. Link with TECLAB

Practices SQL and database design (week 4-5), Python fundamentals, version control and testing. Week 3-4 can double as practice for coursework.
