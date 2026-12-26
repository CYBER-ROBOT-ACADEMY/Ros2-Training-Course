# Example 3: robot operating states with booleans
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

battery_level = 65        # percent
obstacle_distance = 1.4   # meters to the nearest obstacle
safe_distance = 1.0       # meters
emergency_stop = False    # True while the emergency button is pressed

battery_ok = battery_level > 30
path_clear = obstacle_distance >= safe_distance
print("Battery OK:", battery_ok)
print("Path clear:", path_clear)
print("Emergency stop pressed:", emergency_stop)

can_move = battery_ok and path_clear and not emergency_stop
print("Robot may move:", can_move)

needs_attention = battery_level < 20 or emergency_stop
print("Needs attention:", needs_attention)
print("Type of can_move:", type(can_move))
print("Checks passed:", battery_ok + path_clear + (not emergency_stop))
