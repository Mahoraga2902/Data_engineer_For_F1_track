# Store lap times in a list
lap_times = [83.2, 82.5, 81.9, 82.8]

# Open a text file in write mode
with open("driver.txt", "w") as file:

    # Loop through each lap time
    for i in lap_times:

        # Convert each number to a string and write it to the file
        # "\n" moves the next lap time to a new line
        file.write(str(i) + "\n")


# Open the same file in read mode
with open("driver.txt", "r") as file:

    # Read all lines from the file
    laptime = file.readlines()


# Create an empty list to store converted lap times
lap_numbers = []

# Loop through each line read from the file
for i in laptime:

    # Remove newline characters and convert the value to a float
    lap_numbers.append(float(i.strip()))

# Calculate and display the average lap time
print(sum(lap_numbers) / len(lap_numbers))
