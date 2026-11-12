# Program to calculate the motion of an object thrown straight upward

def time_to_peak(vertical_speed, gravity=-32):
    """Returns the time needed to reach the highest point."""
    return -vertical_speed / gravity


def maximum_height(vertical_speed, starting_height=0, gravity=-32):
    """Returns the maximum height reached."""
    time = time_to_peak(vertical_speed, gravity)
    height = (0.5 * gravity * (time ** 2)) + (vertical_speed * time) + starting_height
    return height


# Main program
speed = float(input("Enter the initial vertical speed (ft/s): "))

peak_time = time_to_peak(speed)
max_height = maximum_height(speed)
total_flight_time = peak_time * 2

print("\nResults")
print("----------------------")
print(f"Time to reach maximum height: {peak_time:.2f} seconds")
print(f"Maximum height: {max_height:.2f} feet")
print(f"Total flight time: {total_flight_time:.2f} seconds")