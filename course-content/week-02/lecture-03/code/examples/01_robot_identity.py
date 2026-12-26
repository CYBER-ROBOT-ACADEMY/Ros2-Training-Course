# Example 1: robot names and identifiers with strings
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

robot_name = "ATLAS"
robot_id = "WH-07-ATLAS"

print("Robot name: " + robot_name)
print("First character:", robot_name[0])
print("Lowercase:", robot_name.lower())
print("Name is uppercase:", robot_name.isupper())
print("Length of the ID:", len(robot_id))
print("Position of the first '-':", robot_id.index("-"))
print("New ID:", robot_id.replace("WH-07", "WH-09"))
