#This program is designed to interface a 4-20V microwave radar motion sensor module 
#with the M5Stack Cardputer. Designed to be run in MicroHydra.
#Coded by Herb Delux. RadarSensorCardputer Version 1.0.

#Instructions for connecting the module to the Cardputer:
#Connect GND on module to GND on Cardputer
#Connect VIN on module to 5V on Cardputer
#Connect OUT on module to G2 on Cardputer (left side of Cardputer)

import time
from machine import freq, Pin
from lib.userinput import UserInput
from font import vga1_8x16 as font2
from lib.display import Display
from lib.hydra.config import Config
from lib.hydra import beeper
from neopixel import NeoPixel

redcolor = (255, 0, 0)
blackcolor = (0, 0, 0)

#This is the LED pin
neopin = 21
numleds = 1
neopix = NeoPixel(Pin(neopin, Pin.OUT), numleds)
#Apparently Pin 0, might be involved with the keyboard and button presses?

kb = UserInput()
config2 = Config()

#use_tiny_buf=True uses less RAM but has slower performance.
display2 = Display(use_tiny_buf=False)
blight = display2.backlight
blight.freq(1000)
blight.duty_u16(40000)

beep = beeper.Beeper()

beeps = 1

pin1 = Pin(1, Pin.IN)

def checker():
    
    global beeps
    #This function checks for a positive signal coming from the module into Cardputer pin G1.
    #When a signal is detected it will call the alert() function
    
    #Fill the display and write text
    display2.fill(config2.palette[3])
    display2.text("No motion detected", 25, 35, config2.palette[10], font=font2)
    display2.text("Press any key", 25, 80, config2.palette[6], font=font2)
    display2.text("to disable beeper and LED", 25, 95, config2.palette[6], font=font2)
    display2.show()

    while True:
        
        keys = []
        keys = kb.get_pressed_keys()
        pinvalue = pin1.value()

        #The radar module I tested is at a LOW state when there is no motion, and a HIGH state when motion is detected.
        #Therefore if pin2.value() = 1, I assume it means motion has been detected.
        #Note: when using a Pin.IN, the value is 1 (HIGH), when nothing is connected. However, once you connect something, the value goes to 0 (LOW),
        #unless there is a signal causing it to be 1 (HIGH). This may be confusing when trying to figure out your Pin.Value()'s for IN pins
        if pin1.value() == 1:
            
            alert()
            
        if keys:
            
            if beeps == 0:
                beeps = 1
                display2.fill(config2.palette[5])
                display2.text("Beeper and LED enabled", 25, 10, config2.palette[2], font=font2)
                display2.show()
                time.sleep(1.6)
                
                return
                
            if beeps == 1:
                beeps = 0
                display2.fill(config2.palette[5])
                display2.text("Beeper and LED disabled", 25, 10, config2.palette[2], font=font2)
                display2.show()
                time.sleep(1.6)
                
                return
            
    #pin2.irq(handler=alert(), trigger=Pin.IRQ_LOW_LEVEL, priority=1, wake=None, hard=False)
           
def alert():
    global beeps
    global neopix
    global redcolor
    
    #while pin1.value() == 1:   ----- this would probably be more efficient code
    
    while True:
    #This alerts the user to the motion detected by the module.
    #It beeps (which can be toggled off) for a half second, while changing the color and text on the screen.
    #Once finished, checker() function will start again due to while loop at the bottom of the page.
        if beeps == 1:
            display2.fill(config2.palette[2])
            display2.text("Motion detected!", 45, 50, config2.palette[7], font=font2)
            display2.show()
            
            neopix[0] = redcolor
            neopix.write()
            
            beep.play(notes = ('C4'), time_ms=250, volume=8)
            time.sleep(1.2)
            
            if pin1.value() == 0:
                neopix[0] = blackcolor
                neopix.write()
                checker()
            
        if beeps == 0:
            display2.fill(config2.palette[2])
            display2.text("Motion detected!", 45, 50, config2.palette[7], font=font2)
            display2.show()

            time.sleep(1.2)
            
            if pin1.value() == 0:
                neopix[0] = blackcolor
                neopix.write()
                checker()

#Intro
display2.fill(config2.palette[0])
display2.text("Coded by Spaceherb.", 25, 60, config2.palette[9], font=font2)
display2.show()
time.sleep(2)

#Loop checker() function until something happens
while True:
    checker()