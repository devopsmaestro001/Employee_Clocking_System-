# utils.py
from datetime import datetime

def get_greeting():
    """Return appropriate greeting based on time of day"""
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        return "Good morning"
    elif 12 <= current_hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"

def show_menu():
    """Display the main menu"""
    print("\n" + "="*40)
    print("    EMPLOYEE CLOCKING SYSTEM")
    print("="*40)
    print("1. Clock In")
    print("2. Clock Out")
    print("3. View All Records")
    print("4. View Employee Summary")
    print("5. Clear All Records")
    print("6. Exit")
    print("="*40)

def format_time_display(dt):
    """Format datetime for display"""
    return dt.strftime('%Y-%m-%d %H:%M:%S')

def format_time_iso(dt):
    """Format datetime for ISO storage"""
    return dt.isoformat()