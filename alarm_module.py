import datetime  # To get the current date and time
import time      # To pause the program for 1 second in each loop
from playsound import playsound  # To play the alarm sound

class Alarm:
    # Constructor that takes the alarm time (as string) and an optional sound file path
    def __init__(self, time_str , sound_file = "alarm_sound.mp3"):
        self.time_str = time_str
        self.sound_file = sound_file

    # Method to wait until the current time matches the alarm time, then play the sound
    def wait_and_ring(self):
        print(f"⏳ Alarm set for {self.time_str}")
        while True:
            # Get current time in "HH:MM" format
            now = datetime.datetime.now().strftime("%H:%M")

            # Check if it's time to ring the alarm
            if now == self.time_str:
                print("⏰ Wake up!")
                try:
                    # Try to play the alarm sound
                    playsound(self.sound_file)
                    break  
                except:
                    # If there's an error playing the sound
                    print("Could not play sound.")
                    break
            # Wait for 1 second before checking the time again
            time.sleep(1)
