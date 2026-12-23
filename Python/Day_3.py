# Store lap times in a list
lap_times = [82.4, 81.9, 82.1, 81.7]

# Loop through each lap time
for lap in lap_times:

    # Check if the lap time is below 82 seconds
    if lap < 82:
        print("Good lap:", lap)

    # Execute if the lap time is 82 seconds or higher
    else:
        print("Needs improvement:", lap)
