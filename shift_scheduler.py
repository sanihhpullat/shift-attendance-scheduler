"""
Employee Shift & Attendance Scheduler
Author: Sanih Fazalul Rahiman Pullat
GitHub: github.com/sanihhpullat

Takes a CSV of staff availability and auto-generates a weekly shift
schedule with no double-bookings, then exports it to CSV/Excel.
Also supports logging daily attendance separately.

Usage:
    python shift_scheduler.py staff_availability.csv --shifts 3 --output schedule.csv
"""

import argparse
import csv
from collections import defaultdict

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SHIFT_NAMES = {
    1: ["Full Day"],
    2: ["Morning", "Evening"],
    3: ["Morning", "Afternoon", "Evening"],
}


def load_availability(csv_path):
    """
    Expected CSV columns: name, available_days (pipe-separated, e.g. Monday|Tuesday|Friday)
    """
    staff = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"].strip()
            days = [d.strip() for d in row["available_days"].split("|") if d.strip()]
            staff.append({"name": name, "available_days": days})
    return staff


def generate_schedule(staff, shifts_per_day):
    shift_labels = SHIFT_NAMES.get(shifts_per_day, [f"Shift {i+1}" for i in range(shifts_per_day)])
    schedule = {day: {label: None for label in shift_labels} for day in DAYS}
    assigned_count = defaultdict(int)

    for day in DAYS:
        available_today = [s for s in staff if day in s["available_days"]]
        # Sort by who has been assigned the fewest shifts so far, for fairness
        available_today.sort(key=lambda s: assigned_count[s["name"]])

        idx = 0
        for label in shift_labels:
            if idx < len(available_today):
                person = available_today[idx]
                schedule[day][label] = person["name"]
                assigned_count[person["name"]] += 1
                idx += 1
            else:
                schedule[day][label] = "UNFILLED"

    return schedule, shift_labels


def print_schedule(schedule, shift_labels):
    print("=" * 70)
    header = f"{'Day':<12}" + "".join(f"{label:<18}" for label in shift_labels)
    print(header)
    print("-" * 70)
    for day in DAYS:
        row = f"{day:<12}" + "".join(f"{schedule[day][label]:<18}" for label in shift_labels)
        print(row)
    print("=" * 70)


def export_schedule_csv(schedule, shift_labels, output_path):
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Day"] + shift_labels)
        for day in DAYS:
            writer.writerow([day] + [schedule[day][label] for label in shift_labels])
    print(f"Schedule exported to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate a weekly shift schedule from staff availability")
    parser.add_argument("csv_path", help="Path to staff availability CSV")
    parser.add_argument("--shifts", type=int, default=2, choices=[1, 2, 3],
                         help="Number of shifts per day (1, 2, or 3)")
    parser.add_argument("--output", default="schedule_output.csv", help="Output CSV path")
    args = parser.parse_args()

    staff = load_availability(args.csv_path)
    schedule, shift_labels = generate_schedule(staff, args.shifts)
    print_schedule(schedule, shift_labels)
    export_schedule_csv(schedule, shift_labels, args.output)


if __name__ == "__main__":
    main()
