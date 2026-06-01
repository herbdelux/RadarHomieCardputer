## RadarHomieCardputer
### Radar Motion Sensor Program for Cardputer 

Credit to echo-lalia for MicroHydra.

I bought a pack of microwave radar sensors from Amazon: [Link to radar modules](https://www.amazon.com/Ferwooh-RCWL-0516-Microwave-Detection-Induction/dp/B0D1MQP5GQ)

They take a 4V-28V input voltage for power. The Cardputer's grove port allows 5V out, so I figured that should work.

One of the chips on the module handles the actual radar math calculations. So when it detects motion, it simply sends a HIGH (3.3V) signal out of the OUT pin for a short amount of time. That's it. 

So whenever you receive that HIGH signal, you know the module thinks it has detected motion.

I've tested them with solid objects and it does seem to work through objects such as doors. It is very sensitive, so you'll probably want to set down the Cardputer (with the sensor attached somehow) when trying to detect motion.

You need to create, and solder in, a 3-pin header, since they don't come with any. It's a bit easier than it sounds. Thankfuly the modules tend to come in packs of 3+, so if you mess one up, learn from it and try again.

INSERT PICTURE OF HEADERED MODULE

INSERT PICTURE OF MODULE CONNECTED TO CARDPUTER

### Instructions for preparing and connecting the module:

> 0. Make sure your 5V switch is set to OUT (next to the grove port on the left side of the Cardputer).
>
> 1. Solder in a 3-pin header into the middle three holes of the radar module. Make sure the long ends of the header are sticking out the side with the black microchips. See the image above. 
The header pins should be soldered into the GND, OUT, and VIN holes. 
>
> 2. Connect 3 female to female GPIO/Dupont jumper wires to the long ends of the header.
>
> 3. If you have a grove extender from M5Stack available, insert it into your grove port. Then instead of F-to-F Dupont connectors, use an M-to-F. Connect the male ends of the GPIO/Dupont into the black, red, and white holes (GND, 5V, and G1). 
>
> If you don't have a grove extender, use the female to female GPIO jumper cables, and connect the module to the Cardputer.   
>  -VIN connects to 5V  
>  -OUT connects to G1  
>  -GND connects to GND
>
> 4. If you want, try to find a way to mount the wired up module to the Cardputer. I personally cut out two small squares of velcro and mounted it in the way you can see in the image above. That mounting point doesn't block any functions on that back of the Cardputer. 

### Instructions for running the program:

> 1. Install MicroHydra using M5 Launcher, or flash it directly to the device using something like esptool.
>
> 2. Move RadarHomieCardputer.py into the "apps" folder on your Cardputer's SD card. MicroHydra will automatically create this folder when you install and run it. You can also create it manually. 
>
> 3. Launch MicroHydra. Use the arrow keys to find RadarHomieCardputer.py, press OK or G0 to run it. 
>
> 4. Press any key to enable or disable the beeper and LED. You may want to run silent.
>
> 5. When motion is detected the screen text and color will change, the LED will turn on, and the beeper will sound (if enabled). Make sure to hold the Cardputer extremely still, or to set it down on a solid surface. Even the slightest movement of the device will trigger a motion detection, since these radar modules have high sensitivity in my opinion. 

Written by Herb Delux.