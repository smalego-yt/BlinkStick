import random
from blinkstick import blinkstick
import time

def Morph (led, sendChannel, nrLEDs, color1, color2, shiftTime, NrSteps):
    redT, greenT, blueT = color1
    redS = (color2[0] - color1[0]) / NrSteps
    greenS = (color2[1] - color1[1]) / NrSteps
    blueS = (color2[2] - color1[2]) / NrSteps

    for step in range(NrSteps + 1):
        data = [round(greenT), round(redT), round(blueT)] * nrLEDs
        if step < NrSteps:
            redT += redS
            greenT += greenS
            blueT += blueS

        print("Step:", step)
        print("RGB:", redT, greenT, blueT)
        print("GRB:", round(greenT), round(redT), round(blueT))
        print("Channel:", sendChannel)
        print("Min value:", min(data))
        print("Max value:", max(data))

        invalid = [x for x in data if not isinstance(x, int) or not 0 <= x <= 255]

        if invalid:
            print("INVALID COLOUR VALUES:", invalid)
            break

        led.set_led_data(sendChannel, data)
        time.sleep(shiftTime/NrSteps)
