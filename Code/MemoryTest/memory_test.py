import random

# to add new data for the memory test, simply add new entries to the dictionary below
def generate_data():
    return {
        "Temperature": lambda: random.uniform(-40, 85),# (°C)
        "Pressure": lambda: random.uniform(300, 1100),# (hPa)
        "Humidity": lambda: random.uniform(0, 100),# (%)
        
        "Ground_Altitude": lambda: random.uniform(0, 800),# (m)
        "Longitude": lambda: random.uniform(-180, 180),# (°)
        "Latitude": lambda: random.uniform(-90, 90),# (°)
        "Speed": lambda: random.uniform(0, 30),# (m/s)
        "N_Rotation": lambda: random.uniform(0, 360),# (°)
        
        "Gamma": lambda: random.uniform(0, 100),# (CPM)
        "CO₂": lambda: random.uniform(300, 500),# (ppm)
        "CO": lambda: random.uniform(300, 500),# (ppm)
        
        "UV-A": lambda: random.uniform(0, 100),# (counts/µW/cm²)
        "UV-B": lambda: random.uniform(0, 100),#  (counts/µW/cm²)
        
        "O₃": lambda: random.uniform(0, 10),#  (nA)
        "NO₂": lambda: random.uniform(0, 10),#  (nA)
        "VOC": lambda: random.uniform(0, 500),
        
        "PM10": lambda: random.uniform(0, 100),# (µg/m³)
        "PM 2.5": lambda: random.uniform(0, 100),# (µg/m³)
        "PM 1": lambda: random.uniform(0, 100),# (µg/m³)        
    }

seconds = 75 # for how long is the satellite in the air
step = 0.5 # how many times per second to send info
packets = seconds / step + 1 # calculate packet count

header = "Time," + ",".join(generate_data().keys()) + "\n" # generate the header from the to_test list
data = header

cur_time = -step # we dont start at 0 because else our thing starts at 0.5 cuz of the first increase in the loop
while packets > 0:
    cur_time += step
    
    to_test = generate_data() # Generate random values for each thing we are measuring
    data += f"{cur_time}," + ",".join(f"{value():.2f}" for value in to_test.values()) + "\n" # append to the data string

    packets -= 1

data = data.rstrip("\n") # remove the last \n

# dump it all into a file
with open("./Code/MemoryTest/data.csv", "w", encoding="utf-8") as f:
    f.write(data)
