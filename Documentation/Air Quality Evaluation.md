# Air Quality Evaluation

An important secondary goal of ours, aside from gamma radiation measuring, is getting an evaluation of the air quality.

For reference, this is the breakdown of good quality air (multiply by 10000 to get in ppm):

- N₂: ~78.08%
- O₂: ~20.95%
- Ar: ~0.93%
- CO₂: ~0.04%
- Trace gases (Ne, He, CH₄, Kr, H, O₃...): <0.01%

## What Criteria We Will Measure

- CO₂ (DONE)
- CO (DONE)
- NOX (N₂) (DONE)
- VOC (DONE)
- PM2.5 (Small vehicles from exhaust) (DONE)
- PM10 (Dust, pollen, debris...) (DONE)
- PM1 (Gas particles) (DONE)
- O3  (DONE)
- Rn (Radon) (Lung cancerigen)
- Humidity (40%-55%) (DONE)

## Possible approaches

- We can use multiple sensors to sense things like CO₂ or N₂
  - For CO₂, we can use the SCD41
  - For VOC and NOx, we can use the SGP41
  - For UV-A and UV-B, we can use the VEML6075
  - For PM1.0, PM2.5, PM4, and PM10, we can use SPS30
  - Humidity is already measured by the BME280
  - For CO , DFRobot SEN0466
  - For NO₂ Alphasense NO2-B4
  - For Ground-level O₃, Alphasense O3-B4