# main.py
from clock_operations import clock_in, clock_out
from file_operations import view_records, view_employee_summary, clear_records
from utils import show_menu

def main():
    """Main program function"""
    while True:
        show_menu()
        choice = input("Select an option (1-6): ").strip()
        
        if choice == "1":
            clock_in()
        
        elif choice == "2":
            clock_out()
        
        elif choice == "3":
            view_records()
        
        elif choice == "4":
            view_employee_summary()
        
        elif choice == "5":
            clear_records()
        
        elif choice == "6":
            print("Goodbye!")
            break
        
        else:
            print("Invalid option! Please try again.")

if __name__ == "__main__":
    main()
