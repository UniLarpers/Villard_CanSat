import math
from matplotlib import ticker
import matplotlib.pyplot as plt

bme_data = open("Code/Graphing/BME_data.csv", "r").read()
data_points = len(bme_data.split("\n")) - 2
data = bme_data.split("\n")[1:data_points + 1]

time_axis_values = []
temperature_axis_values = []

for i in range(data_points):
    time_axis_values.append(data[i].split(",")[0])
    temperature_axis_values.append(float(data[i].split(",")[1]))

plt.figure(figsize=(15, 5))
plt.plot(time_axis_values, temperature_axis_values, color='blue', marker='o', linestyle='-')
plt.gca().xaxis.set_major_locator(ticker.MaxNLocator(10))

plt.title("Temperature graph")
plt.xlabel("Time")
plt.ylabel("Temperature")

plt.savefig("Code/Graphing/Temperature_graph.png", dpi=300, bbox_inches="tight")