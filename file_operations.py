import os
from datetime import datetime

RECORD_FILE = "employee_records.txt"
def view_records():
    if not os.path.exists(RECORD_FILE):
        print("No records found.")
        return

    print("\n--- Employee Records ---")
    with open(RECORD_FILE, "r") as file:
        for line in file:
            print(line.strip())

def view_employee_summary():
    if not os.path.exists(RECORD_FILE):
        print("No records found.")
        return

    records = {}
    with open(RECORD_FILE, "r") as file:
        for line in file:
            name, status, timestamp = line.strip().split(",")
            records.setdefault(name, []).append(status, timestamp)

    print("\n--- Employee Summary ---")
    for name, actions in records.items():
        print(f"\n{name}:")
        for status, timestamp in actions:
            print(f"   {status} at {timestamp}")

def clear_records():
    confirm = input("Are you sure you want to clear all records? (y/n): ").lower()
    if confirm == "y":
        open(RECORD_FILE, "w").close()
        print("All records cleared.")
    else:
        print("Operation cancelled.")