# Example 8: the properties of a robot in a dictionary
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

robot = {
    "name": "ATLAS",
    "type": "arm",
    "joints": 6,
    "max_speed": 1.2
}

print("Robot name:", robot["name"])
print("Payload:", robot.get("payload", "not set"))
robot["payload"] = 5.0             # a new key-value pair
robot["max_speed"] = 1.0           # an existing value is updated
print("Updated robot:", robot)
print("Number of properties:", len(robot))
