from datetime import datetime
# Function to clock in
def clock_in():
  input("Press Enter to clock in") 
  clock_in_time = datetime.now()
  print(f"Clocked in at: {clock_in_time.strftime('%H:%M:%S')}")
  return clock_in_time
# Function to clock out
def clock_out():
  input("Press Enter to clock out")
  clock_out_time = datetime.now()
  print(f"Clocked out at: {clock_out_time.strftime('%H:%M:%S')}")
  return clock_out_time
# Function to calculate total time worked
def calculate_time(clock_in_time, clock_out_time):
  time_worked = clock_out_time - clock_in_time
  hours, remainder = divmod(time_worked.seconds, 3600)
  minutes, seconds = divmod(remainder, 60)
  print(f"Total time worked: {hours} hours, {minutes} minutes,{seconds} seconds.")
#Main program
def main():
  print("welcome_to_Employee_clocking_system")
  clock_in_time = clock_in()
  clock_out_time = clock_out()
  calculate_time(clock_in_time,clock_out_time)
if __name__ == "__main__":
  main()
  
  