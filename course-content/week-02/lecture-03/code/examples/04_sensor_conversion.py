# Example 4: converting sensor readings that arrive as text
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.

raw_distance = "1.75"     # a distance sensor reading, received as text
raw_count = "12"          # a robot counter, received as text

print("Type of the reading:", type(raw_distance))
distance = float(raw_distance)
count = int(raw_count)
print("Distance + 0.25 =", distance + 0.25)
print("Robots + 1 =", count + 1)
print("Whole meters:", int(distance))
print("Distance: " + str(distance) + " m")

try:
    print(int(raw_distance))
except ValueError:
    print("Error: int() cannot convert the text '1.75'; use float() first")
