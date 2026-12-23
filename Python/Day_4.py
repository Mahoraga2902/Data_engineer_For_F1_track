# Define a function to analyse lap times
def race_analysis(laptimes):

    # Find and display the fastest lap
    print("Fastest:", min(laptimes))

    # Calculate and display the average lap time
    print("Average:", sum(laptimes) / len(laptimes))


# Store lap times for Driver A
driver_a = [82.4, 81.9, 82.1, 81.7]

# Store lap times for Driver B
driver_b = [83.1, 82.8, 82.5, 82.9]

# Call the function for Driver A
race_analysis(driver_a)

# Call the function for Driver B
race_analysis(driver_b)
