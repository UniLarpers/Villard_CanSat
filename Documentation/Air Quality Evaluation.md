# Air Quality Evaluation

An important secondary goal of ours, aside from gamma radiation measuring, is getting an evaluation of the air quality.

For reference, this is the breakdown of good quality air (multiply by 10000 to get in ppm):

- N₂: ~78.08%
- O₂: ~20.95%
- Ar: ~0.93%
- CO₂: ~0.04%
- Trace gases (Ne, He, CH₄, Kr, H, O₃...): <0.01%

## What Criteria We Will Measure
- CO₂
- CO
- NO₂
- VOC
- PM2.5
- PM10
- PM1
- O₃
- Humidity

## Possible approaches
- We can use multiple sensors to sense things:
  - For CO₂ - 030-8-0010 K30 FR Fast Response 10,000 ppm CO2 Sensor
  - For VOC - BME688
  - For UV-A and UV-B - VEML6075
  - For PM1.0, PM2.5, PM4, and PM10 - BMV080
  - Humidity is already measured by the BME280
  - For CO - DFRobot SEN0466
  - For NO₂ and O₃ - Alphasense OX-A431