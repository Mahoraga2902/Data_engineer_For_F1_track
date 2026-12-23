
# Day 8 - Advanced CSV Handling using DictReader
# Motorsport Data Engineering Learning Journey

# Import the CSV module
import csv


# --------------------------------------------------
# PART 1: READ CSV DATA USING DICTREADER
# --------------------------------------------------

# Create an empty list to store lap times
lap_times = []

# Create an empty list to store driver names
drivers = []

# Open the existing CSV file in read mode
with open("race_data2.csv", "r") as file:

    # Create a DictReader object
    # It uses the first row as column headings
    reader = csv.DictReader(file)

    # Loop through each row in the CSV file
    for row in reader:

        # Extract driver name using the column heading
        drivers.append(row["Driver"])

        # Extract lap time and convert it from string to float
        lap_times.append(float(row["Lap Time"]))


# --------------------------------------------------
# PART 2: CALCULATE LAP TIME STATISTICS
# --------------------------------------------------

# Find the fastest lap (lowest lap time)
fastest_lap = min(lap_times)

# Find the slowest lap (highest lap time)
slowest_lap = max(lap_times)

# Calculate the average lap time
average_lap = sum(lap_times) / len(lap_times)


# --------------------------------------------------
# PART 3: DISPLAY LAP TIME ANALYSIS
# --------------------------------------------------

# Display the fastest lap
print("Fastest Lap:", fastest_lap)

# Display the slowest lap
print("Slowest Lap:", slowest_lap)

# Display the average lap time
print("Average Lap:", average_lap)


# --------------------------------------------------
# PART 4: FIND THE DRIVER WITH THE FASTEST LAP
# --------------------------------------------------

# Loop through the indexes of the lap_times list
for i in range(len(lap_times)):

    # Compare each lap time with the fastest lap
    if lap_times[i] == fastest_lap:

        # Display the name of the driver with the fastest lap
        print("Fastest Driver:", drivers[i])
