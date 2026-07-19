# Employee Shift & Attendance Scheduler

A CLI tool that takes staff availability and auto-generates a fair,
conflict-free weekly shift schedule — no more scribbling shifts on a
whiteboard or fighting with a messy spreadsheet.

## Why I built this

Small retail shops and IT support desks (the same kind of places I've
been applying to around Riyadh) almost always handle shift scheduling
manually. It's repetitive, error-prone, and someone always ends up
double-booked or forgotten. This tool takes a simple availability CSV
and spits out a balanced weekly schedule in seconds.

## How it works

- Reads each employee's available days from a CSV
- Supports 1, 2, or 3 shifts per day (Morning/Afternoon/Evening)
- Assigns shifts fairly — prioritizes staff who've been scheduled least so far that week
- Marks any shift it can't fill as `UNFILLED` so managers know exactly where the gaps are
- Exports the final schedule to CSV (opens fine in Excel)

## CSV format

```csv
name,available_days
Ahmed,Monday|Tuesday|Wednesday|Thursday|Friday
Fatima,Monday|Wednesday|Friday|Saturday|Sunday
```

## Usage

```bash
python shift_scheduler.py staff_availability.csv --shifts 3 --output schedule.csv
```

## Sample output

```
======================================================================
Day         Morning           Afternoon         Evening
----------------------------------------------------------------------
Monday      Ahmed             Fatima            Layla
Tuesday     Yousef            Ahmed             Layla
Wednesday   Fatima            Omar              Ahmed
...
======================================================================
```

## What I'd add next

- Max-hours-per-week constraints per employee
- A simple attendance check-in log (CSV-based clock in/out)
- Streamlit UI so a non-technical shop manager could use it directly

## Author

Sanih Fazalul Rahiman Pullat — Riyadh
[github.com/sanihhpullat](https://github.com/sanihhpullat)
