
# Day 7 - CSV Files
# Motorsport Data Engineering Learning Journey

# Import the CSV module
import csv


# --------------------------------------------------
# PART 1: CREATE A CSV FILE
# --------------------------------------------------

# Open a CSV file in write mode
with open("race_data2.csv", "w", newline="") as file:

    # Create a CSV writer object
    writer = csv.writer(file)

    # Write the column headings
    writer.writerow(["Driver", "Team", "Lap Time"])

    # Write driver information into the CSV file
    writer.writerow(["Max Verstappen", "Red Bull", 81.9])
    writer.writerow(["Lewis Hamilton", "Ferrari", 82.2])
    writer.writerow(["Lando Norris", "McLaren", 82.5])

# Display a confirmation message
print("Race data saved successfully!")


# --------------------------------------------------
# PART 2: READ THE CSV FILE
# --------------------------------------------------

print("\n--- RACE DATA ---")

# Open the CSV file in read mode
with open("race_data2.csv", "r") as file:

    # Create a CSV reader object
    reader = csv.reader(file)

    # Loop through every row in the CSV file
    for row in reader:

        # Display the current row
        print(row)


# --------------------------------------------------
# PART 3: EXTRACT DRIVER NAMES
# --------------------------------------------------

# Create an empty list to store driver names
names = []

# Open the CSV file
with open("race_data2.csv", "r") as file:

    # Create a CSV reader object
    reader = csv.reader(file)

    # Skip the header row
    next(reader)

    # Loop through each driver's information
    for row in reader:

        # Extract the first column (Driver name)
        names.append(row[0])

# Display all driver names
print("\n--- DRIVER NAMES ---")
print(names)


# --------------------------------------------------
# PART 4: ANALYSE LAP TIMES
# --------------------------------------------------

# Create an empty list to store lap times
lap_times = []

# Open the CSV file
with open("race_data2.csv", "r") as file:

    # Create a CSV reader object
    reader = csv.reader(file)

    # Skip the header row
    next(reader)

    # Loop through each driver's information
    for row in reader:

        # Extract the third column (Lap Time)
        # Convert the string value into a float
        lap_times.append(float(row[2]))

# Calculate the fastest lap
fastest_lap = min(lap_times)

# Calculate the slowest lap
slowest_lap = max(lap_times)

# Calculate the average lap time
average_lap = sum(lap_times) / len(lap_times)

# Display the analysis results
print("\n--- LAP TIME ANALYSIS ---")
print("Fastest Lap:", fastest_lap)
print("Slowest Lap:", slowest_lap)
print("Average Lap:", average_lap)
