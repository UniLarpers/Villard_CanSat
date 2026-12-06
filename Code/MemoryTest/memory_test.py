import random

# to add new data for the memory test, simply add new entries to the dictionary below
def generate_data():
    return {
        "Temperature (°C)": lambda: random.uniform(-40, 85),
        "Pressure (hPa)": lambda: random.uniform(300, 1100),
        "Humidity (%)": lambda: random.uniform(0, 100),
        
        "Ground_Altitude (m)": lambda: random.uniform(-500, 9000),
        "Longitude (°)": lambda: random.uniform(-180, 180),
        "Latitude (°)": lambda: random.uniform(-90, 90),
        "Speed (m/s)": lambda: random.uniform(0, 30),
        "N_Rotation (°)": lambda: random.uniform(0, 360),
        
        "Gamma (CPM)": lambda: random.uniform(0, 100),
        "CO₂ (ppm)": lambda: random.uniform(300, 500),
        "CO (ppm)": lambda: random.uniform(300, 500),
        
        "UV-A (counts/µW/cm²)": lambda: random.uniform(0, 100),
        "UV-B (counts/µW/cm²)": lambda: random.uniform(0, 100),
        "O₃ (nA)": lambda: random.uniform(0, 10),
        "NO₂ (nA)": lambda: random.uniform(0, 10),
        
        "NOX": lambda: random.uniform(0, 500),
        "VOC": lambda: random.uniform(0, 500),
        
        "PM10 (µg/m³)": lambda: random.uniform(0, 100),
        "PM 2.5 (µg/m³)": lambda: random.uniform(0, 100),
        "PM 1 (µg/m³)": lambda: random.uniform(0, 100),        
    }

seconds = 75 # for how long is the satellite in the air
step = 0.5 # how many times per second to send info
packets = seconds / step + 1 # calculate packet count

header = "Time (s)," + ",".join(generate_data().keys()) + "\n" # generate the header from the to_test list
data = header

cur_time = -step # we dont start at 0 because else our thing starts at 0.5 cuz of the first increase in the loop
while packets > 0:
    cur_time += step
    
    to_test = generate_data() # Generate random values for each thing we are measuring
    data += f"{cur_time}," + ",".join(f"{value():.2f}" for value in to_test.values()) + "\n" # append to the data string

    packets -= 1

data = data.rstrip("\n") # remove the last \n

# dump it all into a file
with open("./Code/MemoryTest/data.csv", "w") as f:
    f.write(data)
