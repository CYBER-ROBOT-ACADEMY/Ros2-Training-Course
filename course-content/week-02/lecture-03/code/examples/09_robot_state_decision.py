# Example 9: choosing the state of a mobile robot with conditions
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

# Inputs that a mobile robot reads again and again (fixed values here: change them and run again)
emergency_button = False
battery_level = 55          # percent
obstacle_distance = 0.8     # meters to the nearest obstacle
slow_distance = 1.0         # closer than this: drive slowly
stop_distance = 0.3         # closer than this: stop

if emergency_button:
    state = "EMERGENCY_STOP"
elif obstacle_distance < stop_distance:
    state = "STOP"
elif battery_level < 20:
    state = "RETURN_TO_CHARGER"
elif obstacle_distance < slow_distance:
    state = "DRIVE_SLOW"
else:
    state = "DRIVE"

print("Battery:", battery_level, "%  Obstacle:", obstacle_distance, "m")
print("Robot state:", state)
