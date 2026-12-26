# Example 11: reusable robot functions
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.


def battery_is_low(level, limit=20):
    return level < limit


def meters_to_cm(distance_m):
    return distance_m * 100


def report(name, level):
    if battery_is_low(level):
        print(name, "needs charging:", level, "%")
    else:
        print(name, "is ready:", level, "%")


report("ATLAS", 80)
report("ROVER", 15)
print("Low with a 50 % limit?", battery_is_low(45, limit=50))
print("1.5 m in cm:", meters_to_cm(1.5))
