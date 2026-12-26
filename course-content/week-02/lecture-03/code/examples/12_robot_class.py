# Example 12: a mobile robot as a class
# Lecture 03, Python for Robotics (Part 1). Illustrative: this program only prints text and controls no robot.


class MobileRobot:

    total_robots = 0

    def __init__(self, name, battery):
        self.name = name
        self.battery = battery
        self.position = 0
        MobileRobot.total_robots += 1

    def move(self, distance):
        if self.battery < 10:
            return f"{self.name} cannot move: battery too low"
        self.position += distance
        self.battery -= distance * 2
        return f"{self.name} moved to {self.position} m, battery {self.battery}%"

    def charge(self):
        self.battery = 100
        return f"{self.name} is charged"


rover = MobileRobot("ROVER", 30)
nano = MobileRobot("NANO", 8)
print(rover.move(5))
print(nano.move(2))
print(nano.charge())
print(nano.move(2))
print("Robots in the system:", MobileRobot.total_robots)
