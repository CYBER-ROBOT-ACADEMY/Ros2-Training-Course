# Example 6: a small map of the floor as a 2D list
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

# 0 = free cell, 1 = obstacle
grid = [
    [0, 0, 1],
    [0, 1, 0],
    [0, 0, 0]
]

print("Row 0, column 2:", grid[0][2])
print("Row 1:", grid[1])
grid[2][1] = 1                     # the robot detects a new obstacle
print("Updated grid:", grid)
print("Is row 2, column 0 free?", grid[2][0] == 0)
