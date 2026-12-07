import csv
import matplotlib.pyplot as plt
from matplotlib import ticker

raw_data = open("Code/Graphing/MaxGraph/sample_data.csv", "r", newline="")
reader = csv.reader(raw_data)
header = next(reader) # skip first line
data_rows = [row for row in reader if row] # delete blank rows

time_axis_values = [row[0] for row in data_rows] # get the time values (first value of each row)
things_to_graph = [header[i] for i in range(1, len(header))] # get all the stuff to graph from the header (except for time)

for i in range(len(things_to_graph)):
    thing = things_to_graph[i] # the name of the thing we are graphing
    second_axis_values = [float(row[i + 1]) for row in data_rows] # get the values for the thing to graph (has to be i+1 since the first value is always time)

    figure, chart = plt.subplots(figsize=(15, 5))
    chart.plot(time_axis_values, second_axis_values, color='blue', marker='', linestyle='-')

    chart.set_title(f"{thing} graph")
    chart.set_xlabel("Time (s)")
    chart.set_ylabel(thing)

    chart.xaxis.set_major_locator(ticker.MaxNLocator(10)) # create intervals on the x axis, since else there will be extreme cluttering
    plt.setp(chart.get_xticklabels(), rotation=45, ha="right") # rotate the x axis labels

    figure.savefig(f"Code/Graphing/CristiGraph/{thing.replace(' ', '')}_graph.png", dpi=300, bbox_inches="tight")
    plt.close(figure) # if you forget this, you'll just stack all graphs on top of each other