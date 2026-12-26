# Example 5: the joint positions of a robot arm in a list
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

joint_angles = [0, 45, -30, 90]    # degrees, joints 1 to 4

print("Joint 1:", joint_angles[0])
print("First three joints:", joint_angles[:3])

joint_angles.append(15)            # a fifth joint is added
print("After append:", joint_angles)
joint_angles.remove(-30)           # the joint at -30 degrees is removed
print("After remove:", joint_angles)
joint_angles.pop()                 # the last joint is removed
print("After pop:", joint_angles)

print("Index of 90:", joint_angles.index(90))
print("Joints at 0 degrees:", joint_angles.count(0))
joint_angles[1] = 50               # joint 2 gets a new position
print("Joint 2 changed:", joint_angles)
print("Number of joints:", len(joint_angles))
