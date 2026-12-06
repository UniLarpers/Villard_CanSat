import random

to_test = [
    "Temperature (°C)",
    "Pressure (hPa)",
    "Humidity (%)",
    "SeaAltitude (m)",
    "GroundAltitude (m)",
    "Radiation (CPM)",
    "Longitude (°)",
    "Latitude (°)",
    "Speed (m/s)",
    "CO2 (ppm)",
    "UVb (mW/cm²)",
    "NOX_VOC (ppm)",
    "PM10 (µg/m³)",
    "PM 2.5 (µg/m³)",
    "PM 1 (µg/m³)",
    "Gamma (µSv/h)",
    "O3 (ppm)",
    "N_Rotation (°)",
]

seconds = 75 # how long is the satellite in the air
step = 0.5 # how many times per second to send info
packets = seconds / step + 1 # calculate packet count

header = "Time (s)," + ",".join(to_test) + "\n" # generate the header from the to_test list
data = header

cur_time = -step # we dont start at 0 because else our thing starts at 0.5 cuz of the first increase in the loop
while packets > 0:
    cur_time += step

    # Generate random values for each thing we are measuring
    temperature = random.uniform(-40, 85)
    pressure = random.uniform(300, 1100)
    humidity = random.uniform(0, 100)
    seaAltitude = random.uniform(-500, 9000)
    groundAltitude = random.uniform(-500, 9000)
    radiation = random.uniform(0, 100)
    longitude = random.uniform(-180, 180)
    latitude = random.uniform(-90, 90)
    speed = random.uniform(0, 30)
    co2 = random.uniform(300, 500)
    uvb = random.uniform(0, 10)#add UV-A
    nox_voc = random.uniform(0, 10)# separate them
    pm10 = random.uniform(0, 100)
    pm25 = random.uniform(0, 100)
    pm1 = random.uniform(0, 100)
    gamma = random.uniform(0, 10)
    o3 = random.uniform(0, 10)
    n_rotation = random.uniform(0, 360)

    # append to the data string
    data += f"{cur_time},{temperature:.2f},{pressure:.2f},{humidity:.2f},{seaAltitude:.2f},{groundAltitude:.2f},{radiation:.2f},{longitude:.2f},{latitude:.2f},{speed:.2f},{co2:.2f},{uvb:.2f},{nox_voc:.2f},{pm10:.2f},{pm25:.2f},{pm1:.2f},{gamma:.2f},{o3:.2f},{n_rotation:.2f}\n"

    packets -= 1

data = data.rstrip("\n") # remove the last \n

# dump it all into a file
with open("./Code/MemoryTest/data_v1.csv", "w") as f:
    f.write(data)
