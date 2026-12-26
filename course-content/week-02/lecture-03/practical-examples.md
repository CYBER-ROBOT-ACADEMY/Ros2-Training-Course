# Lecture 03 — Python for Robotics (Part 1): practical examples

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · **Practical examples** · [Resources](resources.md)

Practical examples for Lecture 03, in the order of the lecture. Examples 1 to 4 use the original material of the lecture: the course notebook, the class and module examples, and the hands-on exercise. Examples 5 to 17 are short programs that practise one lecture topic each with a robotics scenario. Paths are relative to the folder of this lecture, `course-content/week-02/lecture-03` in your copy of the course repository.

**Requirements:** Python 3 (Ubuntu 24.04 includes Python 3.12); the programs use only the Python standard library. The notebook also needs Jupyter, set up in [the Jupyter steps of the lecture](lecture-content.md#install-the-jupyter-extention), from installing the extension to registering the kernel.

**About the code:** every program here is illustrative: it prints what a robot program would calculate or decide, and none of them connects to or moves a robot. Code that moves a real robot needs safety checks, such as joint limits, an emergency stop, and a clear working area, and the supervision of your instructor.

| # | Example | Lecture topic | File |
|---|---|---|---|
| 1 | [Run the course notebook](#1--run-the-course-notebook) | All topics | [Python_Robotics_Tutorial.ipynb](code/Python_Robotics_Tutorial.ipynb) |
| 2 | [Run the original class examples](#2--run-the-original-class-examples) | Classes and objects | [robot_class.py](code/robot_system/classes/robot_class.py) |
| 3 | [Run the original module example](#3--run-the-original-module-example) | Modules and imports | [main.py](code/robot_system/modules/main.py) |
| 4 | [Hands-on exercise: robot operation decision](#4--hands-on-exercise-robot-operation-decision) | Variables, numbers, strings, booleans | Your own program |
| 5 | [Robot names and identifiers](#5--robot-names-and-identifiers) | String Variables | [01_robot_identity.py](code/examples/01_robot_identity.py) |
| 6 | [Battery voltage and sensor readings](#6--battery-voltage-and-sensor-readings) | Basic Arithmetic | [02_battery_and_sensors.py](code/examples/02_battery_and_sensors.py) |
| 7 | [Robot operating states](#7--robot-operating-states) | Booleans (True and False) | [03_robot_states.py](code/examples/03_robot_states.py) |
| 8 | [Sensor readings that arrive as text](#8--sensor-readings-that-arrive-as-text) | Common Beginner Mistakes | [04_sensor_conversion.py](code/examples/04_sensor_conversion.py) |
| 9 | [Joint positions in a list](#9--joint-positions-in-a-list) | Lists in Python | [05_joint_list.py](code/examples/05_joint_list.py) |
| 10 | [A floor map as a 2D list](#10--a-floor-map-as-a-2d-list) | 2D Lists (Nested Lists) | [06_grid_map.py](code/examples/06_grid_map.py) |
| 11 | [A fixed home position as a tuple](#11--a-fixed-home-position-as-a-tuple) | Tuples in Python | [07_home_position.py](code/examples/07_home_position.py) |
| 12 | [Robot properties in a dictionary](#12--robot-properties-in-a-dictionary) | Dictionaries in Python | [08_robot_config.py](code/examples/08_robot_config.py) |
| 13 | [Choosing the state of a mobile robot](#13--choosing-the-state-of-a-mobile-robot) | Python Conditions -- Teaching the Robot to Decide | [09_robot_state_decision.py](code/examples/09_robot_state_decision.py) |
| 14 | [Repeated robot operations](#14--repeated-robot-operations) | While Loops in Python | [10_robot_loops.py](code/examples/10_robot_loops.py) |
| 15 | [Reusable robot functions](#15--reusable-robot-functions) | Python Functions -- Teaching the Robot to Reuse Intelligence | [11_robot_functions.py](code/examples/11_robot_functions.py) |
| 16 | [A mobile robot as a class](#16--a-mobile-robot-as-a-class) | Classes and Objects in Python | [12_robot_class.py](code/examples/12_robot_class.py) |
| 17 | [Using your own robot module](#17--using-your-own-robot-module) | Python Modules & Imports -- Teaching the Robot to Use External Skills | [13_use_robot_sensors.py](code/examples/13_use_robot_sensors.py) |

---

## 1 · Run the course notebook

**Objective:** run every example of the Python material in one place and compare the results with the lecture.
**Lecture section:** [Introduction to Python Programming with Emphasis on Robotics Applications](lecture-content.md#introduction-to-python-programming-with-emphasis-on-robotics-applications).

**Code:** [code/Python_Robotics_Tutorial.ipynb](code/Python_Robotics_Tutorial.ipynb)

**Execution:** open the notebook in VS Code, click **Select Kernel**, choose **Python (myenv)**, and click **Run All**. Run the cells from top to bottom: later cells use variables created by earlier ones.

**Expected output:** every code cell shows its result; the notebook on GitHub shows the results of a complete run for comparison. Two cells in *Common Beginner Mistakes* stop with an error on purpose:

```text
NameError: name 'speed' is not defined
TypeError: can only concatenate str (not "int") to str
```

The cells that start with `%%writefile` save `robot.py` and `sensors.py` next to the notebook, for the import examples.

**Explanation:** the notebook contains the examples of the lecture in the same order, plus a second class example, a `RobotArm` class with `move()` and `display_info()` methods, and more module examples with `time` and `math`.

**Robotics application:** notebooks are a common tool for trying an idea step by step, for example a new sensor filter, before it becomes part of a robot program.

## 2 · Run the original class examples

**Objective:** run the five class examples of the lecture as one program.
**Lecture section:** [Classes and Objects in Python](lecture-content.md#classes-and-objects-in-python).

**Code:** [code/robot_system/classes/robot_class.py](code/robot_system/classes/robot_class.py)

**Execution:**

```bash
cd code/robot_system/classes
python3 robot_class.py
```

**Expected output:**

```text
A New Robot Has Been Activated
A New Robot Has Been Activated
A New Robot Has Been Activated
<class '__main__.Robot'>
Atlas Humanoid 90
Rover
Nano
I am Atlas, a Humanoid robot.
Rover is performing task: Inspect Area
0
3
Nano has been powered off.
2
0
There Are 2 Robots In The System
Robotics Control System Online
I am Atlas, a Humanoid robot.
I am Atlas, a Humanoid robot.
```

**Explanation:** the file builds the `Robot` class step by step, as the lecture does: object creation, instance attributes, instance methods, class attributes, and class and static methods. Each step defines the class again, so `Robot.total_robots` starts again from 0 in steps 4 and 5.

**Robotics application:** a fleet of robots is modelled as many objects of one class, each with its own name, type, and battery level.

## 3 · Run the original module example

**Objective:** import your own module, as in Part 2 and Part 3 of the modules section.
**Lecture section:** [Python Modules & Imports -- Teaching the Robot to Use External Skills](lecture-content.md#python-modules--imports----teaching-the-robot-to-use-external-skills).

**Code:** [code/robot_system/modules/](code/robot_system/modules/): `robot_utils.py` is the module (the lecture calls it `robot_controller.py`), `main.py` uses it, and `build_in_module.py` holds the examples of Part 1 with `random`.

**Execution:**

```bash
cd code/robot_system/modules
python3 main.py
```

Then remove the `#` in front of the four lines from `# robot_utils.move_forward(2)` to `# print(f"Obstacle at: {distance} cm")` in `main.py`, save it, and run it again.

**Expected output:** the first run prints the module object; the path is that of your computer:

```text
<module 'robot_utils' from '…/code/robot_system/modules/robot_utils.py'>
```

After you remove the `#` from the four lines, the run adds:

```text
Robot moving forward 2 meters
Robot turning LEFT
Reading distance sensor...
Obstacle at: 25 cm
```

**Explanation:** `import robot_utils` runs `robot_utils.py` once and gives access to its functions through the module name. Python finds the module because it is in the same folder as `main.py`. The other examples in both files, commented out, show aliases and `from … import …`.

**Robotics application:** a robot project keeps its movement, sensor, and safety code in separate modules that the main program imports.

## 4 · Hands-on exercise: robot operation decision

**Objective:** decide with variables, arithmetic, string functions, and booleans whether a factory robot may operate.
**Lecture section:** [Hands-On (Robot Operation Decision)](lecture-content.md#hands-on-robot-operation-decision).

**Code:** write your own program, for example `robot_operation.py`, from the scenario and the task requirements of the exercise.

**Execution:** `python3 robot_operation.py`

**Expected output:** the robot name, the broken ratio, the battery level, the obstacle status, and one of the two final messages listed in the exercise. Try several values: the robot may operate only when every condition of the exercise holds.

**Explanation:** the exercise combines the sections before it: variables for the robot's data, a division for the broken ratio, `isupper()` for the naming rule, and comparisons joined with `and` and `not` for the decision. A reference solution is not published.

**Robotics application:** an operation check like this runs before a robot starts working, and blocks it when any safety condition fails.

---

## 5 · Robot names and identifiers

**Objective:** store a robot's name and ID in strings, and inspect them with indexes and string functions.
**Lecture sections:** [String Variables](lecture-content.md#string-variables) · [String Functions](lecture-content.md#string-functions).

**Code:** [code/examples/01_robot_identity.py](code/examples/01_robot_identity.py)

```python
robot_name = "ATLAS"
robot_id = "WH-07-ATLAS"

print("Robot name: " + robot_name)
print("First character:", robot_name[0])
print("Lowercase:", robot_name.lower())
print("Name is uppercase:", robot_name.isupper())
print("Length of the ID:", len(robot_id))
print("Position of the first '-':", robot_id.index("-"))
print("New ID:", robot_id.replace("WH-07", "WH-09"))
```

**Execution:** from the folder `code/examples`, run `python3 01_robot_identity.py`.

**Expected output:**

```text
Robot name: ATLAS
First character: A
Lowercase: atlas
Name is uppercase: True
Length of the ID: 11
Position of the first '-': 2
New ID: WH-09-ATLAS
```

**Explanation:** Indexes start at 0. `lower()` and `replace()` return a new string and leave the variable unchanged; `isupper()` returns a boolean; `index()` returns the position of the first match.

**Robotics application:** Robot names, IDs, joint names, and ROS 2 topic names are strings that programs check, compare, and build.

## 6 · Battery voltage and sensor readings

**Objective:** calculate with integers and floats, and use `%`, `round()`, `min()`, `max()`, `abs()`, and `pow()` on robot values.
**Lecture sections:** [Basic Arithmetic](lecture-content.md#basic-arithmetic) · [Modulus Operator](lecture-content.md#modulus-operator) · [Built-in Numeric Functions](lecture-content.md#built-in-numeric-functions).

**Code:** [code/examples/02_battery_and_sensors.py](code/examples/02_battery_and_sensors.py)

```python
battery_voltage = 11.1      # volts, a battery with 3 cells
cell_count = 3
distance_front = 1.75       # meters, three distance sensors
distance_left = 0.62
distance_right = 2.4
target_angle = 90           # degrees
measured_angle = 87.5       # degrees
wheel_ticks = 1030          # encoder ticks counted so far
ticks_per_turn = 360

print("Voltage per cell:", round(battery_voltage / cell_count, 2))
print("Closest obstacle:", min(distance_front, distance_left, distance_right), "m")
print("Farthest reading:", max(distance_front, distance_left, distance_right), "m")
print("Average distance:", round((distance_front + distance_left + distance_right) / 3, 2), "m")
print("Angle error:", abs(measured_angle - target_angle), "degrees")
print("Ticks after the last full wheel turn:", wheel_ticks % ticks_per_turn)
print("Area covered by a 2 m sensor range:", round(3.14159 * pow(2, 2), 2), "square meters")
```

**Execution:** from the folder `code/examples`, run `python3 02_battery_and_sensors.py`.

**Expected output:**

```text
Voltage per cell: 3.7
Closest obstacle: 0.62 m
Farthest reading: 2.4 m
Average distance: 1.59 m
Angle error: 2.5 degrees
Ticks after the last full wheel turn: 310
Area covered by a 2 m sensor range: 12.57 square meters
```

**Explanation:** `/` always returns a float, and `round(value, 2)` keeps two decimals. `min()` and `max()` accept more than two numbers. `%` gives the remainder: 1030 ticks are two full turns of 360 ticks and 310 ticks more.

**Robotics application:** Battery monitoring, choosing the closest obstacle, and measuring how far a joint is from its target are everyday calculations in robot software.

## 7 · Robot operating states

**Objective:** turn sensor values into booleans with comparisons, and combine them with `and`, `or`, and `not`.
**Lecture sections:** [Booleans (True and False)](lecture-content.md#booleans-true-and-false) · [Logical Operators](lecture-content.md#logical-operators) · [Boolean Values as Numbers](lecture-content.md#boolean-values-as-numbers-important-concept).

**Code:** [code/examples/03_robot_states.py](code/examples/03_robot_states.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 03_robot_states.py`.

**Expected output:**

```text
Battery OK: True
Path clear: True
Emergency stop pressed: False
Robot may move: True
Needs attention: False
Type of can_move: <class 'bool'>
Checks passed: 3
```

**Explanation:** `and` needs every part to be `True`, so one failed check is enough to stop the robot; `or` needs only one `True` part. Because `True` behaves like 1, adding booleans counts the checks that passed. Change `emergency_stop` to `True` and run the program again: `Robot may move` becomes `False`.

**Robotics application:** A robot moves only when every safety condition holds, and asks for attention when any problem appears.

## 8 · Sensor readings that arrive as text

**Objective:** convert text to numbers and numbers to text with `float()`, `int()`, and `str()`.
**Lecture sections:** [Common Beginner Mistakes](lecture-content.md#common-beginner-mistakes) · [Boolean with Strings](lecture-content.md#boolean-with-strings).

**Code:** [code/examples/04_sensor_conversion.py](code/examples/04_sensor_conversion.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 04_sensor_conversion.py`.

**Expected output:**

```text
Type of the reading: <class 'str'>
Distance + 0.25 = 2.0
Robots + 1 = 13
Whole meters: 1
Distance: 1.75 m
Error: int() cannot convert the text '1.75'; use float() first
```

**Explanation:** Values read from a file, a serial port, or the keyboard are text. `float()` and `int()` turn them into numbers, `int()` of a float drops the decimals, and `str()` turns a number into text so that `+` can join it to other text. `int('1.75')` raises a `ValueError`, which the `try`/`except` block catches. The second mistake in *Common Beginner Mistakes*, `speed + 5` with `speed = "10"`, is fixed the same way: `int(speed) + 5` gives 15.

**Robotics application:** Many sensors and devices send their readings as text, which a robot program must convert before it can calculate with them.

## 9 · Joint positions in a list

**Objective:** keep the joint angles of an arm in one list, and read and change them with indexes and list methods.
**Lecture section:** [Lists in Python](lecture-content.md#lists-in-python).

**Code:** [code/examples/05_joint_list.py](code/examples/05_joint_list.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 05_joint_list.py`.

**Expected output:**

```text
Joint 1: 0
First three joints: [0, 45, -30]
After append: [0, 45, -30, 90, 15]
After remove: [0, 45, 90, 15]
After pop: [0, 45, 90]
Index of 90: 2
Joints at 0 degrees: 1
Joint 2 changed: [0, 50, 90]
Number of joints: 3
```

**Explanation:** `append()` adds at the end, `remove()` deletes the first matching value, and `pop()` deletes the last item. `index()` and `count()` search the list, and assigning to an index replaces one value.

**Robotics application:** A robot arm's position is a list of joint values, one for each joint; ROS 2 reports joint positions as such lists.

## 10 · A floor map as a 2D list

**Objective:** store a small map in a 2D list and read and change single cells.
**Lecture section:** [2D Lists (Nested Lists)](lecture-content.md#2d-lists-nested-lists).

**Code:** [code/examples/06_grid_map.py](code/examples/06_grid_map.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 06_grid_map.py`.

**Expected output:**

```text
Row 0, column 2: 1
Row 1: [0, 1, 0]
Updated grid: [[0, 0, 1], [0, 1, 0], [0, 1, 0]]
Is row 2, column 0 free? True
```

**Explanation:** `grid[row][column]` selects the row first and then the column. Assigning to `grid[2][1]` changes one cell of the map.

**Robotics application:** Mobile robots plan their paths on grid maps, in which each cell is free or occupied.

## 11 · A fixed home position as a tuple

**Objective:** store values that must not change in a tuple, and see what happens when code tries to change them.
**Lecture section:** [Tuples in Python](lecture-content.md#tuples-in-python).

**Code:** [code/examples/07_home_position.py](code/examples/07_home_position.py)

```python
home_position = (0.0, 0.5, 0.3)    # x, y, z in meters: must not change

print("Home position:", home_position)
print("Home height (z):", home_position[2])
print("x and y:", home_position[:2])

try:
    home_position[2] = 0.4
except TypeError as error:
    print("Cannot change a tuple:", error)
```

**Execution:** from the folder `code/examples`, run `python3 07_home_position.py`.

**Expected output:**

```text
Home position: (0.0, 0.5, 0.3)
Home height (z): 0.3
x and y: (0.0, 0.5)
Cannot change a tuple: 'tuple' object does not support item assignment
```

**Explanation:** A tuple is read with indexes and slices like a list, but it cannot be changed: assigning to an item raises a `TypeError`, which the `try`/`except` block catches and prints.

**Robotics application:** Fixed coordinates, such as a home position or the pose of a charging station, are good candidates for tuples.

## 12 · Robot properties in a dictionary

**Objective:** describe a robot with key-value pairs, and read, add, and update them.
**Lecture section:** [Dictionaries in Python](lecture-content.md#dictionaries-in-python).

**Code:** [code/examples/08_robot_config.py](code/examples/08_robot_config.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 08_robot_config.py`.

**Expected output:**

```text
Robot name: ATLAS
Payload: not set
Updated robot: {'name': 'ATLAS', 'type': 'arm', 'joints': 6, 'max_speed': 1.0, 'payload': 5.0}
Number of properties: 5
```

**Explanation:** Values are read by key. `get()` returns a default value when a key does not exist, assigning to a new key adds a pair, and assigning to an existing key updates its value.

**Robotics application:** Robot configurations, such as names, joint counts, speed limits, and payloads, are naturally stored as dictionaries; ROS 2 parameters follow the same name-value idea.

## 13 · Choosing the state of a mobile robot

**Objective:** choose one state out of several with an `if`/`elif`/`else` chain, putting the safety checks first.
**Lecture section:** [Python Conditions -- Teaching the Robot to Decide](lecture-content.md#python-conditions----teaching-the-robot-to-decide).

**Code:** [code/examples/09_robot_state_decision.py](code/examples/09_robot_state_decision.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 09_robot_state_decision.py`.

**Expected output:**

```text
Battery: 55 %  Obstacle: 0.8 m
Robot state: DRIVE_SLOW
```

**Explanation:** Python checks the conditions from the top and runs only the first block whose condition is `True`, so the order sets the priority. Change the inputs and run the program again: `emergency_button = True` gives `EMERGENCY_STOP`, `obstacle_distance = 0.2` gives `STOP`, `battery_level = 15` with `obstacle_distance = 2.0` gives `RETURN_TO_CHARGER`, and `battery_level = 80` with `obstacle_distance = 2.5` gives `DRIVE`.

**Robotics application:** Mobile robots choose their behavior from their sensors many times a second, and the safety conditions always come first.

## 14 · Repeated robot operations

**Objective:** repeat robot operations with `while` and `for`, and control loops with `break`, `else`, and `continue`.
**Lecture sections:** [While Loops in Python](lecture-content.md#while-loops-in-python) · [For Loops in Python](lecture-content.md#for-loops-in-python) · [for-else Loop](lecture-content.md#for-else-loop) · [Loop Control Keywords](lecture-content.md#loop-control-keywords).

**Code:** [code/examples/10_robot_loops.py](code/examples/10_robot_loops.py)

```python
battery = 100
steps = 0
while battery > 20:
    battery -= 15
    steps += 1
print("Steps before charging:", steps, "| battery:", battery)

# for: check every distance reading
readings = [2.1, 1.4, 0.4, 3.0]
for distance in readings:
    if distance < 0.5:
        print(distance, "m: obstacle")
    else:
        print(distance, "m: clear")

# for with indexes, break, and else: find the first robot with a low battery
robot_names = ["ATLAS", "ROVER", "NANO"]
battery_levels = [80, 15, 60]
for index in range(len(robot_names)):
    if battery_levels[index] < 20:
        print(robot_names[index], "needs charging")
        break
else:
    print("All robots have enough battery")

# continue: skip invalid (negative) sensor values
raw_values = [1.2, -1.0, 0.8]
for value in raw_values:
    if value < 0:
        continue
    print("Valid reading:", value)
```

**Execution:** from the folder `code/examples`, run `python3 10_robot_loops.py`.

**Expected output:**

```text
Steps before charging: 6 | battery: 10
2.1 m: clear
1.4 m: clear
0.4 m: obstacle
3.0 m: clear
ROVER needs charging
Valid reading: 1.2
Valid reading: 0.8
```

**Explanation:** The `while` loop repeats until the battery is at 20 % or less. The first `for` loop checks every reading. The second one uses indexes to read two lists together and stops at the first low battery with `break`, so its `else` block does not run. `continue` skips the negative value and goes on with the next one.

**Robotics application:** Robots repeat the same steps all the time: reading sensors, checking every joint, and searching a list of robots or targets.

## 15 · Reusable robot functions

**Objective:** define functions with parameters, default values, and return values, and call one function from another.
**Lecture sections:** [Python Functions -- Teaching the Robot to Reuse Intelligence](lecture-content.md#python-functions----teaching-the-robot-to-reuse-intelligence) · [Using Default Parameter Values](lecture-content.md#using-default-parameter-values).

**Code:** [code/examples/11_robot_functions.py](code/examples/11_robot_functions.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 11_robot_functions.py`.

**Expected output:**

```text
ATLAS is ready: 80 %
ROVER needs charging: 15 %
Low with a 50 % limit? True
1.5 m in cm: 150.0
```

**Explanation:** `battery_is_low()` returns a boolean and uses the default limit of 20 unless a call gives another one. `report()` performs an action and returns nothing; it calls `battery_is_low()`, so the check is written only once.

**Robotics application:** Robot programs are built from small functions, one for each check or action, that can be tested and reused on their own.

## 16 · A mobile robot as a class

**Objective:** model a robot as a class with attributes, methods, and a class attribute shared by all robots.
**Lecture section:** [Classes and Objects in Python](lecture-content.md#classes-and-objects-in-python).

**Code:** [code/examples/12_robot_class.py](code/examples/12_robot_class.py)

```python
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
```

**Execution:** from the folder `code/examples`, run `python3 12_robot_class.py`.

**Expected output:**

```text
ROVER moved to 5 m, battery 20%
NANO cannot move: battery too low
NANO is charged
NANO moved to 2 m, battery 96%
Robots in the system: 2
```

**Explanation:** Each object keeps its own `name`, `battery`, and `position`, while `total_robots` belongs to the class and counts every robot created. `move()` refuses to move when the battery is below 10 %.

**Robotics application:** ROS 2 nodes written in Python are classes: their attributes hold the robot's state, and their methods react to messages and timers.

## 17 · Using your own robot module

**Objective:** import your own module in two ways: the whole module, and one function with an alias.
**Lecture section:** [Python Modules & Imports -- Teaching the Robot to Use External Skills](lecture-content.md#python-modules--imports----teaching-the-robot-to-use-external-skills).

**Code:** [code/examples/13_use_robot_sensors.py](code/examples/13_use_robot_sensors.py)

The module, `robot_sensors.py`:

```python
SAFE_DISTANCE = 0.5    # meters


def read_distance():
    return 0.42        # a fixed value: this example has no real sensor


def is_obstacle(distance):
    return distance < SAFE_DISTANCE
```

The program, `13_use_robot_sensors.py`:

```python
import robot_sensors
from robot_sensors import is_obstacle as obstacle_ahead

distance = robot_sensors.read_distance()
print("Distance:", distance, "m")
print("Safe distance:", robot_sensors.SAFE_DISTANCE, "m")
print("Obstacle ahead?", obstacle_ahead(distance))
```

**Execution:** from the folder `code/examples`, run `python3 13_use_robot_sensors.py`. `robot_sensors.py` must be in the same folder.

**Expected output:**

```text
Distance: 0.42 m
Safe distance: 0.5 m
Obstacle ahead? True
```

**Explanation:** `robot_sensors.py`, in the same folder, is the module: it defines a constant and two functions. `import robot_sensors` gives access to everything in it through the module name, and `from … import … as …` imports one function under a new name. Run the program from its folder, so that Python finds the module.

**Robotics application:** Robot software is split into modules, such as sensors, motion, and safety, so that each part can be developed and reused on its own.

---

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · **Practical examples** · [Resources](resources.md)
