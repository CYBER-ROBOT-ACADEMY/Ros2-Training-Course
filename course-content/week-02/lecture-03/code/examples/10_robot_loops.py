# Example 10: repeated robot operations with loops
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

# while: drive until the battery reaches the charging level
battery = 100
steps = 0
while battery > 20:
    battery -= 15
    steps += 1
print("Steps before charging:", steps, "| battery:", battery)

# for: check every distance reading
readings = [2.1, 1.4, 0.4, 3.0]
for distance in readings:
    if distance < 0.5:
        print(distance, "m: obstacle")
    else:
        print(distance, "m: clear")

# for with indexes, break, and else: find the first robot with a low battery
robot_names = ["ATLAS", "ROVER", "NANO"]
battery_levels = [80, 15, 60]
for index in range(len(robot_names)):
    if battery_levels[index] < 20:
        print(robot_names[index], "needs charging")
        break
else:
    print("All robots have enough battery")

# continue: skip invalid (negative) sensor values
raw_values = [1.2, -1.0, 0.8]
for value in raw_values:
    if value < 0:
        continue
    print("Valid reading:", value)
