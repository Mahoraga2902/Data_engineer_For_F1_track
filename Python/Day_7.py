# Import the CSV module
import csv

# Open a CSV file in write mode
with open("race_data2.csv", "w", newline="") as file:

    # Create a CSV writer object
    writer = csv.writer(file)

    # Write column headings
    writer.writerow(["Driver", "Team", "Lap Time"])

    # Write driver information
    writer.writerow(["Max Verstappen", "Red Bull", 81.9])
    writer.writerow(["Lewis Hamilton", "Ferrari", 82.2])
    writer.writerow(["Lando Norris", "McLaren", 82.5])

# Display a confirmation message
print("Race data saved")
