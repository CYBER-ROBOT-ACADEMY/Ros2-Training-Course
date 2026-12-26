# A small module with sensor helpers, used by 13_use_robot_sensors.py
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

SAFE_DISTANCE = 0.5    # meters


def read_distance():
    return 0.42        # a fixed value: this example has no real sensor


def is_obstacle(distance):
    return distance < SAFE_DISTANCE
