from datetime import datetime
def clock_in():
    name=input("Enter employee name: ").strip.title
    time_in=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("employee_records.txt", "a") as file:
        file.write(f"{name},IN,{time_in}\n")
    print(f"{name} clocked in at {time_in}")
def clock_out():
    name=input("Enter employee name: ").strip.title
    time_out=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("employee_records.txt", "a") as file:
        file.write(f"{name},OUT,{time_out}\n")
    print(f"{name} clocked out at {time_out}")
