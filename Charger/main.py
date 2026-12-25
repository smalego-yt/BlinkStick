#set_led_data()
#Control all LEDs individually in one frame.

#set_color()
#Change the colour of an individual LED.

#set_led_count()
#Configure how many LEDs you want to control.

import random
from blinkstick import blinkstick
import keyboard
import time

# Find the first BlinkStick device connected to the computer
led = blinkstick.find_first()
if led is None:
    print("No BlinkStick found!")
    quit()

print("BlinkStick connected!")
print("Serial:", led.get_serial())
print("Description:", led.get_description())
print("Number of LEDs: 32")
#print("Number of LEDs:", led.get_led_count())
channel = 0  # Set the channel to 0 (default channel for BlinkStick)
numberOfLEDs = 32  # Set the number of LEDs to control
led.set_led_count(numberOfLEDs)  # Set the number of LEDs to control

#Keep listening for key presses and change the LED colors accordingly
print("Listening for key presses...")
while True:
    event = keyboard.read_event()

    if event.event_type == keyboard.KEY_DOWN:
        if event.name == "esc":
            quit()
        elif event.name == "space":
            print("Space key pressed! RAVE MODE ACTIVATED!")

            # Wait until space is released
            keyboard.wait( "space", suppress=False)

            raave_mode = True
            while raave_mode:
                if keyboard.is_pressed("space"):
                    raave_mode = False
                    print("RAVE MODE DEACTIVATED!")
                    break

                data = []
                for i in range(numberOfLEDs):
                    red = random.randint(0, 255)
                    green = random.randint(0, 255)
                    blue = random.randint(0, 255)
                    data.extend([red, green, blue])

                led.set_led_data(channel=channel, data=data)
                time.sleep(0.1)
        else:
            print("Key pressed:", event.name)

            data = []
            for i in range(numberOfLEDs):
                red = random.randint(0, 255)
                green = random.randint(0, 255)
                blue = random.randint(0, 255)

                data.extend([red, green, blue])
            led.set_led_data(channel=channel, data=data)
            time.sleep(0.1)
