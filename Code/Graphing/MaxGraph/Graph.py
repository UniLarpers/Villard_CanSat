
import pandas as pd
import matplotlib.pyplot as plt
import os
import re

# Read the CSV file
df = pd.read_csv("Code/Graphing/MaxGraph/sample_data.csv")

# Remove completely empty rows
df = df.dropna(how="all")

# Convert all columns to numbers
for column in df.columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Time is used for the X-axis
time = df["Time"]

# Create folder for graphs
output_folder = "Code/Graphing/MaxGraph"
os.makedirs(output_folder, exist_ok=True)

# Keep track of generated graphs
graphs_created = 0

# Create one graph for every measurement
for column in df.columns:

    # Don't create a graph for Time itself
    if column == "Time":
        continue

    # Get sensor measurements
    values = df[column]

    # Skip columns with no usable data
    if values.isna().all():
        continue

    # Create graph
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(
        time,
        values,
        linewidth=1.5,
        marker="."
    )

    # Add title and labels
    ax.set_title(f"{column} over Time")
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel(column)

    # Make graph easier to read
    ax.grid(True, alpha=0.3)
    fig.tight_layout()

    # Make a safe filename
    filename = re.sub(r'[<>:"/\\|?*]', "_", column)

    # Save graph
    fig.savefig(
        f"{output_folder}/{filename}_graph.png",
        dpi=300,
        bbox_inches="tight"
    )

    # Close graph to save memory
    plt.close(fig)

    graphs_created += 1

# Display result
print(f"Successfully created {graphs_created} graphs!")
print(f"Graphs saved in: {output_folder}")
