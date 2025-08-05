from alarm_module import Alarm  # Import the Alarm class from the module
from datetime import datetime  

def main():
    while True:
        # Ask the user to enter the alarm time in 24-hour format
        alarm_input = input("Enter alarm time in HH:MM format (24-hour): ")
        try:
            # Try to convert the input string to a valid time object to validate the format
            datetime.strptime(alarm_input, "%H:%M")

            # Create an Alarm object with the user input
            alarm = Alarm(alarm_input)

            # Start waiting and ring the alarm when the time comes
            alarm.wait_and_ring()
            break 

        except:
            # If the input format is invalid, show an error message
            print("Invalid time format. Please enter in HH:MM (24-hour) format.")

main()



