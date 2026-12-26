# Example 13: using your own robot module
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

import robot_sensors
from robot_sensors import is_obstacle as obstacle_ahead

distance = robot_sensors.read_distance()
print("Distance:", distance, "m")
print("Safe distance:", robot_sensors.SAFE_DISTANCE, "m")
print("Obstacle ahead?", obstacle_ahead(distance))
