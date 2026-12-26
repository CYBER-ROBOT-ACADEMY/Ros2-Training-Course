# Lecture 03 — Python for Robotics (Part 1): resources

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · [Practical examples](practical-examples.md) · **Resources**

Documentation and learning resources for the Python material of Lecture 03, grouped by topic.

**Link status** was checked automatically on 2026-12-26. *Opens* means the page answered normally. *Not confirmed*
means the site refused the automated check; the link may still work in your browser.

## Python language

| Resource | What it is good for | Link status |
|---|---|---|
| [The Python Tutorial (3.12)](https://docs.python.org/3.12/tutorial/) | The official tutorial; it covers the topics of this lecture in a similar order | Opens |
| [An Informal Introduction to Python](https://docs.python.org/3.12/tutorial/introduction.html) | Numbers, strings, indexes, slices, and lists, with short examples to try in the interpreter | Opens |
| [The Python Language Reference](https://docs.python.org/3.12/reference/index.html) | The exact rules of the language, including names and keywords (section *Lexical analysis*) | Opens |
| [Built-in Types](https://docs.python.org/3.12/library/stdtypes.html) | `int`, `float`, `bool`, `str`, `list`, `tuple`, and `dict`, with every string, list, and dictionary method | Opens |
| [Built-in Functions](https://docs.python.org/3.12/library/functions.html) | `print()`, `type()`, `int()`, `float()`, `str()`, `len()`, `max()`, `min()`, `abs()`, `pow()`, `round()`, `range()`, and `dir()` | Opens |
| [Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html) | More on lists, tuples, and dictionaries | Opens |
| [More Control Flow Tools](https://docs.python.org/3.12/tutorial/controlflow.html) | `if`, `elif`, and `else`; `for`, `range()`, `break`, `continue`, and `else` on loops; defining functions and default parameter values | Opens |
| [Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html) | The errors of *Common Beginner Mistakes*, and the `try`/`except` blocks of practical examples 8 and 11 | Opens |
| [Classes](https://docs.python.org/3.12/tutorial/classes.html) | Classes, objects, instance and class attributes, and methods | Opens |
| [Modules](https://docs.python.org/3.12/tutorial/modules.html) | Importing modules, `from … import …`, aliases, and your own modules | Opens |
| [`random`](https://docs.python.org/3.12/library/random.html) · [`math`](https://docs.python.org/3.12/library/math.html) · [`time`](https://docs.python.org/3.12/library/time.html) | The standard modules used in the module examples | Opens |
| [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/) | How to name variables and lay out code so that others can read it; ROS 2 Python code follows it | Opens |

## Development environment

| Resource | What it is good for | Link status |
|---|---|---|
| [Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial) | Running and debugging Python files in VS Code, and choosing the interpreter | Opens |
| [Python extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-python.python) | The extension that adds Python support to VS Code | Opens |
| [Jupyter extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter) | The extension installed at the start of the [Jupyter steps](lecture-content.md#install-the-jupyter-extention) of the lecture | Opens |
| [Jupyter Notebooks in VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) | Opening notebooks, selecting a kernel, and running cells | Opens |
| [Installing the IPython kernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) | What `python -m ipykernel install --user --name=…` does | Opens |
| [Project Jupyter documentation](https://docs.jupyter.org/en/latest/) | Notebooks in general | Opens |
| [`venv` — Creation of virtual environments](https://docs.python.org/3.12/library/venv.html) | How the virtual environment `myenv` of Step 2 works | Opens |

## ROS 2 client libraries

The course installs ROS 2 Jazzy Jalisco, as in Lecture 02; these links point to the Jazzy documentation.

| Resource | What it is good for | Link status |
|---|---|---|
| [About client libraries](https://docs.ros.org/en/jazzy/Concepts/Basic/About-Client-Libraries.html) | How `rclpy` and `rclcpp` are built on the common `rcl` library | Opens |
| [`rclpy` API documentation](https://docs.ros.org/en/jazzy/p/rclpy/) | The ROS 2 client library for Python | Opens |
| [`rclcpp` API documentation](https://docs.ros.org/en/jazzy/p/rclcpp/) | The ROS 2 client library for C++ | Opens |
| [Writing a simple publisher and subscriber (Python)](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html) · [(C++)](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Cpp-Publisher-And-Subscriber.html) | The same first node in both languages; the Python node is a class, built from the fundamentals of this lecture | Opens |
| [Understanding real-time programming](https://docs.ros.org/en/jazzy/Tutorials/Demos/Real-Time-Programming.html) | Why real-time behavior depends on the whole system, not only on the language | Opens |
| [ros2_control](https://control.ros.org/jazzy/index.html) | The ROS 2 framework for controllers and hardware interfaces, written in C++ | Opens |
| [ROS 2 documentation (Jazzy)](https://docs.ros.org/en/jazzy/) | The official documentation | Opens |

## Python for robotics

| Resource | What it is good for | Link status |
|---|---|---|
| [PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics) | A large collection of robotics algorithms, such as localization, path planning, and arm navigation, written in readable Python | Opens |
| [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) | Fast calculation with arrays, the base of most robotics and AI code in Python | Opens |
| [OpenCV-Python tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) | Computer vision in Python | Not confirmed (the site refused the automated check) |
| [PyTorch tutorials](https://docs.pytorch.org/tutorials/) | The AI framework named in *Python and C++ in ROS 2* | Opens |

## Course materials

| Material | What you find there |
|---|---|
| [Lecture content](lecture-content.md) | Python and C++ in ROS 2, and the complete Python material |
| [Practical examples](practical-examples.md) | The original examples and 13 practice programs, with expected outputs |
| [Course notebook](code/Python_Robotics_Tutorial.ipynb) | The examples of the lecture in one Jupyter notebook, with the results of a complete run |
| [code/robot_system/](code/robot_system/) | The original module examples (`modules/`) and class examples (`classes/`) |
| [code/examples/](code/examples/) | The practice programs of practical examples 5 to 17 |

## Credits and license

The Python material of this lecture, its notebook, the files in `code/robot_system/`, and the screenshot
`media/jupyter-extension.png` come from *Introduction to Python Programming with Emphasis on Robotics Applications*,
part of the previous *ROS 2 Basics* course
([source](https://github.com/cyber-ai-dep/ROS2-Basics/tree/main/workshops/fundamentals/python-basics), retrieved on
2026-12-26 at commit `9054973`). Its license notice, unchanged:

```text
Apache License 2.0

Copyright (c) 2026 Robotics Training Program

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
```

**Modifications:** in the lecture content, the original text follows *Python and C++ in ROS 2* as written, with these
changes: emoji were removed; four Markdown errors that changed what readers see were repaired (a code block left open,
an escaped code block, escaped inline code, and stray backslashes in a list); the links of its table of contents point
to its headings; and its images have descriptive alternative text. In the notebook, the solution of the hands-on
exercise, links to images on a local computer, and emoji were removed, a few text errors were corrected, and the
module examples save their files with `%%writefile`. In `code/robot_system/`, emoji were removed from the messages of
`classes/robot_class.py`; the other files are unchanged. *Python and C++ in ROS 2*, the practice programs in
`code/examples/`, and the practical examples were written for this course. The screenshot shows the VS Code
Marketplace; VS Code, Jupyter, and the other products named in this lecture belong to their owners.

**Diagrams:** the eleven diagrams in the lecture content are displayed, as in the original, from the original
repository; they are not stored in this repository and are not covered by its license notice. Eight of them, on lists,
tuples, dictionaries, indentation, `while` and `for` loops, `range()`, and class methods, are graphics by
[PYnative](https://pynative.com/) and belong to their owner. The source of the other three, on variable naming, data
type conversion, and parameters and arguments, is not recorded.

---

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · [Practical examples](practical-examples.md) · **Resources**
