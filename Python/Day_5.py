# Create a dictionary containing Driver A's information
driver_a = {
    "name": "Max Verstappen",
    "team": "Red Bull",
    "car_number": 1,
    "fastest_lap": 81.900
}

# Create a dictionary containing Driver B's information
driver_b = {
    "name": "Charles Leclerc",
    "team": "Ferrari",
    "car_number": 16,
    "fastest_lap": 82.100
}

# Access and display Driver A's name
print(driver_a["name"])

# Access and display Driver A's team
print(driver_a["team"])

# Access and display Driver A's fastest lap
print(driver_a["fastest_lap"])

# Update Driver B's fastest lap
driver_b["fastest_lap"] = 81.900

# Display the updated dictionary
print(driver_b)
