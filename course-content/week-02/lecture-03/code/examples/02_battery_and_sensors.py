# Example 2: battery voltage and sensor readings with numbers
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

battery_voltage = 11.1      # volts, a battery with 3 cells
cell_count = 3
distance_front = 1.75       # meters, three distance sensors
distance_left = 0.62
distance_right = 2.4
target_angle = 90           # degrees
measured_angle = 87.5       # degrees
wheel_ticks = 1030          # encoder ticks counted so far
ticks_per_turn = 360

print("Voltage per cell:", round(battery_voltage / cell_count, 2))
print("Closest obstacle:", min(distance_front, distance_left, distance_right), "m")
print("Farthest reading:", max(distance_front, distance_left, distance_right), "m")
print("Average distance:", round((distance_front + distance_left + distance_right) / 3, 2), "m")
print("Angle error:", abs(measured_angle - target_angle), "degrees")
print("Ticks after the last full wheel turn:", wheel_ticks % ticks_per_turn)
print("Area covered by a 2 m sensor range:", round(3.14159 * pow(2, 2), 2), "square meters")
