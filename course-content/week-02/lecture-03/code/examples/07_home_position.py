# Example 7: a fixed home position as a tuple
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

home_position = (0.0, 0.5, 0.3)    # x, y, z in meters: must not change

print("Home position:", home_position)
print("Home height (z):", home_position[2])
print("x and y:", home_position[:2])

try:
    home_position[2] = 0.4
except TypeError as error:
    print("Cannot change a tuple:", error)
