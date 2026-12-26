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

        led.set_led_data(sendChannel, data)
        time.sleep(shiftTime/NrSteps)

def FadeIn (led, sendChannel, LED, color2, shiftTime, NrSteps):
    redT, greenT, blueT = (0, 0, 0)

    for step in range(NrSteps + 1):
        progress = step / NrSteps
        redT = color2[0] * progress
        greenT = color2[1] * progress
        blueT = color2[2] * progress

        led.set_color(sendChannel, index=LED ,red=round(redT), green=round(greenT), blue=round(blueT))            
        time.sleep(shiftTime/NrSteps)

def GRBColor ():
    r = random.randint(0, 1) * 255
    g = random.randint(0, 1) * 255
    b = random.randint(0, 1) * 255
    
    while (r != 0 and g != 0 and b != 0) or (r == 0 and g == 0 and b == 0):
        r = random.randint(0, 1) * 255
        g = random.randint(0, 1) * 255
        b = random.randint(0, 1) * 255

    return (g, r, b)
