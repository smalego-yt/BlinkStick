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

keyQueue = queue.Queue()

def listen_for_keys():
    while True:
        event = keyboard.read_event()

        if event.event_type == keyboard.KEY_DOWN:
            keyQueue.put(event.name)

# Run keyboard listener in a separate thread
threading.Thread(target=listen_for_keys, daemon=True).start()

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# Charging

c1 = FF.GRBColor()
i = 0
totalPresses = 100000

while i < totalPresses:
    if i % int(totalPresses/numberOfLEDs) == 0:
        FF.FadeIn(led, channel, i//int(totalPresses/numberOfLEDs), c1, 0.1, 50)
        i += 1
    elif i % int(totalPresses/numberOfLEDs/50) == 0:
        c2 = FF.GRBColor()
        FF.Morph(led, channel, i//int(totalPresses/numberOfLEDs) + 1, c1, c2, 0.5, 100)
        c1 = c2
        i += 1
    elif not keyQueue.empty():
        keyQueue.get()
        i += 1

for i in range(numberOfLEDs):
    FF.FadeIn(led, channel, i, (255, 0, 0), 0.5, 50)

"""
loopTime = 1000
c1 = FF.GRBColor()
for i in range(numberOfLEDs):
    FF.FadeIn(led, channel, i, c1, 1, 50)
    time.sleep(loopTime/numberOfLEDs/2)
    c2 = FF.GRBColor()
    FF.Morph(led, channel, i+1, c1, c2, 1, 100)
    c1 = c2
    time.sleep(loopTime/numberOfLEDs/2)
"""

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# RAVE!

while True:
    if not keyQueue.empty():
        keyQueue.get()
        data = []
        for i in range(numberOfLEDs):
            redT = random.randint(0, 255)
            greenT = random.randint(0, 255)
            blueT = random.randint(0, 255)
            data.extend([greenT, redT, blueT])
        led.set_led_data(channel, data)
        time.sleep(0.25)
