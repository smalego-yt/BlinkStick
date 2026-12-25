import random
from blinkstick import blinkstick
import keyboard
import time
import FancyFunctions as FF
import threading
import queue

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# Preperations for program

# Connect to the first BlinkStick device found
led = blinkstick.find_first()
if led is None:
    print("No BlinkStick found!")
    quit()
print("BlinkStick connected!")
print("Serial:", led.get_serial())
print("Description:", led.get_description())
print("Number of LEDs: 32")
#print("Number of LEDs:", led.get_led_count())

# Prepare the LED
channel = 0 
numberOfLEDs = 32
led.set_led_count(numberOfLEDs)

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# Queue presses
key_queue = queue.Queue()

def listen_for_keys():
    while True:
        event = keyboard.read_event()

        if event.event_type == keyboard.KEY_DOWN:
            key_queue.put(event.name)

# Run keyboard listener in a separate thread
threading.Thread(target=listen_for_keys, daemon=True).start()

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

c1 = (255, 0, 0)  # Red
c2 = (0, 0, 255)  # Blue
FF.Morph(led, channel, 5, c1, c2, 3, 100)
