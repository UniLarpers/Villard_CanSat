# ESP32 Pin Shortage
Unfortunately, our ESP32-C3 super mini has quite a small amount of pins (13). That isn't even close to enough for what we need. The scope of our project is constantly expanding, and this small ESP simply won't cut it.

## Possible Solutions
* We thought about getting new ESPs, but that simply isn't something we want.
* We also thought about using multiple ESPs, but that would be a nightmare, since getting them to sync between each other is a whole headache in itself.

## Actual Solution
This is the PCF8575:

<img src="../Images/PCF8575.png" width="200px">

It is an adapter, which gives us about 8 extra pins. It is small enough to fit. 8 pins should be enough for our ambitions.