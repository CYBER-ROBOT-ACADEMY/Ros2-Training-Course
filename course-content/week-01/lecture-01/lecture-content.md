# Lecture 01 — Robot fundamentals: lecture content

[Course index](../../../README.md#curriculum) · **Lecture content** · [Practical examples](practical-examples.md) · [Resources](resources.md) · [Week 01 task](../tasks/weekly-task.md)

## 1. Lecture title and number

L01 Robot fundamentals: lecture 1 of 20

**Today you learn:** what the course project is, the skills behind a robot, the main types of robots, and how a robot
arm is built and moves. After the lecture, Quiz 01 on Google Classroom checks what you learned.

> **If you missed the lecture**
>
> - Follow this file from top to bottom. Self-study time: about 2–3 hours.
> - Checkpoint 1 has a worked example in [practical examples, Example 1](practical-examples.md#example-1--checkpoint-1-watch-the-robots-then-connect-them-to-the-project). This lecture has no code and no report; take Quiz 01
>   on Google Classroom before L02.
> - The live robot demonstrations are shown on the shared screen. For self-study, use the recording when it is
>   available, or the walkthrough below. Later in the lecture, the instructor uses RViz to explain
>   arm anatomy and motion; you do not need to install ROS 2 today.

## 2. Unit

U1 — Robotics Fundamentals, Linux and Python

**Before this lecture:** nothing. No robotics or programming experience is assumed.

**Setup check:** join the online lecture and open the pictures in this file.

**Expected result:** you can see and hear the shared screen, and the pictures load. There is no terminal command for
this check. Linux, Git, and the course workspace are introduced in L02.

If a link or image fails, use the copy of the lecture folder supplied by the instructor.

**Bring:** a charged laptop with a browser, and a notebook. The local images support offline work.

## 3. Learning objectives

Start by seeing what the course is working toward: robots that use a camera and software to act on objects. Then look
inside such a system, from its mechanical parts and electronics to its software. Finally, examine one arm closely enough
to describe how it moves.

By the end of this lecture, trainees will be able to:

1. Explain the final project and identify a mechanical, an electronics, and a software contribution to it.
2. Compare robot forms and label an arm's base, links, joints, and tool.
3. Find a serial arm's DOF by counting its independent joint motions, and distinguish forward from inverse kinematics.

## 4. Topics and subtopics

- Welcome: what you will build
  - Opening talks, and who teaches you
  - Why picking up a screwdriver is hard for a robot
  - Where robots work, and what this field can do for you
  - What ROS 2 is, and why we use it
  - The course in five steps
  - Two live robot demonstrations: a robot that draws portraits, and a colour-based pick and place
  - The final project and the camera-to-arm pipeline
  - How the course works
  - Your questions about the course, then the break
- What is a robot?
  - Robot types
  - The skill areas: mechanical, electronics, software and control, integration and testing
- Meet a robot arm
  - The DOF of your own arm
  - Base, links, joints, tool flange, and end effector
- Links, joints, DOF, and kinematics
  - Joint types: joints that turn and joints that slide
  - Forward and inverse kinematics
  - Counting DOF
  - The arm in RViz

**Safety.** These rules apply whenever a physical robot is shown. Trainees need no hardware.

- The live demonstrations are operated by the instructor. Anyone near the robot stays outside its working area and
  follows the operator's instructions.
- Keep hands away from the arm, the gripper or pen, the objects, and the fixtures while the system is enabled. Do not
  move an object during a run.
- Before motion, the operator explains the stop procedure and identifies the emergency stop. Report an unexpected
  movement immediately.
- A collaborative robot still needs a suitable installation and task-specific safeguards. Its name does not make contact
  with a moving arm safe.
- If a hardware demonstration is not ready for supervised use, watch a recording or a simulated demonstration instead.

## 5. Detailed explanation

### 5.1 Welcome: what you will build

**Why:** seeing the destination makes the coming Linux commands, Python exercises, and robot models meaningful.

#### Opening talks

The evening opens with two short talks: one from our head of department, and one from the head of the IEEE Jordan
Section.

#### Who teaches you

I am **Majd Hammad**. I teach this lecture, and later the unit where you make a robot arm move (U2). You will meet two
more instructors today, each with a robot: **Khaled Al Ahmad**, who teaches you Linux and Python (U1), and **Mahmoud
Hamam**, who teaches you to make the robot see and recognise things (U3 and U4).

#### Chess or a screwdriver?

Which is harder for you: beating the world chess champion, or picking up a screwdriver from a messy table? For a robot,
it is the other way around. A computer beat the world chess champion in 1997, but picking objects from a messy table is
still being worked on. In chess, the computer knows exactly where every piece is. On a table, the robot has to find the
screwdriver, recognise it, work out which way it is lying, and move the arm there without hitting anything else.

![Which one is harder? Left: a chessboard, to beat the world chess champion. Right: a messy table with a screwdriver half under a box, to pick up the screwdriver.](media/chess-or-screwdriver.png)

#### Why robots, and why now

**A question:** how many robots work in factories today, all over the world?

Guess a number before you read on. Robots and AI are both growing quickly:

- About **5 million** robots work in factories around the world (the latest count, from the end of 2025). Factories are
  expected to add about **655,000** new ones in 2026: more than one every minute.
- The world is expected to spend about **$2.67 trillion** on AI in 2026, about **1.9 trillion JOD**: more than five
  billion dinars a day.

![Two figures for 2026: 5 million robots work in factories, with 655,000 new ones expected in 2026; 1.9 trillion JOD spent on AI in 2026, a forecast, more than 5 billion JOD every day. The 5 million are only in factories. With homes, warehouses, and hospitals, there are more than 40 million robots, our estimate.](media/robots-and-ai-numbers.png)

This course is where the two meet: a robot arm that uses a camera and software to decide what to do. The sources of
these figures are in [resources](resources.md#figures-used-in-the-opening).

#### Where robots work

![Nine places where robots work, with more than 40 million robots in use, our estimate. Homes, more than 34 million, estimate; factories, 5 million; warehouses, more than 1 million at Amazon alone; hotels and restaurants, more than 55,000, estimate; cleaning large buildings, more than 44,000, estimate; farms, more than 17,000, estimate; hospitals, more than 12,000 da Vinci surgical robots; inspection and dangerous places, more than 6,400, estimate; Mars, 2 NASA rovers.](media/where-robots-work.png)

The five million robots above are **only the ones in factories**. Robots in other places are counted separately:

| Where                           | Robots in use                                               | Sold in 2025                                             |
| ------------------------------- | ----------------------------------------------------------- | -------------------------------------------------------- |
| Factories                       | 5 million                                                   | More than 600,000                                        |
| Homes, such as robot vacuums    | More than 34 million *                                      | 34.2 million                                             |
| Warehouses and transport        | More than 1 million at Amazon alone                         | About 117,500                                            |
| Hotels and restaurants          | More than 55,000 *                                          | About 56,000                                             |
| Cleaning large buildings        | More than 44,000 *                                          | About 45,000                                             |
| Farms                           | More than 17,000 *                                          | About 17,000                                             |
| Hospitals                       | More than 12,000 da Vinci surgical robots, from one company | About 15,300 medical robots, of which 8,400 are surgical |
| Inspection and dangerous places | More than 6,400 *                                           | About 6,500                                              |
| Mars                            | 2 NASA rovers                                               | —                                                       |

\* Our estimate, because there is no official count: at least the robots sold in 2025, if they still work. The real
number is probably higher, because older robots are not included.

**How many robots are there in total?** Nobody has an official number. Our own careful estimate is **more than 40
million**: 5 million in factories, 34.2 million home robots sold in 2025 alone, and 1 million at Amazon. The real number
is probably higher, because many older home robots still work.

Why do we use robots? The reason is usually the same: the work is dull, dirty, or dangerous, or it needs the same
precise movement again and again.

**Think about it:** where could a robot help in a place that you know, such as a shop, a factory, or a farm near you?

#### What this can do for you

![Jobs that use these skills: robotics software engineer, computer vision engineer, automation engineer, and researcher or your own idea. What you take with you: your own project repository, your code in Python and ROS 2, an AI model that you trained, and a robot arm that sorts in simulation.](media/what-this-can-do-for-you.png)

Different jobs use different parts of this course. A robotics software engineer writes the programs that move robots
(U2). A computer vision engineer teaches machines to see (U3 and U4). An automation engineer puts robots to work in
factories. This course is a first step toward these jobs, not a full qualification for them. You finish with work of
your own that you can show: your code, your trained model, and your final project.

#### What is ROS 2, and why do we use it?

![Four programs of one robot, camera, recognise, plan, and arm, all talk to each other through ROS 2. Three reasons to use it: the parts work together, you do not start from zero, and it is free and open source.](media/what-is-ros2.png)

One robot runs many programs at the same time: one reads the camera, one recognises objects, one plans the movement, and
one moves the arm. **ROS 2** lets these programs talk to each other. ROS stands for Robot Operating System, but it is
not an operating system like Windows or Linux. It is a set of software libraries and tools for building robots.

We use it for three reasons:

- **The parts work together.** You can change one program, such as the camera program, and keep the others.
- **You do not start from zero.** Many tools are ready to use, such as RViz to see the robot and MoveIt 2 to plan its
  movement.
- **It is free and open source.** Anyone can use it, read its code, and improve it.

You start to use ROS 2 yourself in U2. For now, remember one idea: many programs, one robot, and ROS 2 between them.

#### The course in five steps

You build one robot system, and every unit adds one part to it:

![One robot, five steps, and you build every step. U1 Think, 6 lectures: robot basics and kinematics, then Python that decides which item goes where. U2 Move, 7 lectures: a simulated arm picks an item and drops it in its bin. U3 See, 3 lectures: the camera finds items anywhere on the mat. U4 Recognise, 3 lectures: an AI model you train tells the items apart. Join, 1 lecture and the project: all the steps in one system that sorts items.](media/course-journey.png)

First the robot gets a plan, then an arm that moves, then a camera to find the items, and then an AI model to recognise
them. In the final project, you join all of it. That is **20 lectures, 40 hours**, over 10 weeks.

The same five steps in detail:

| Step                                             | By the end, you can…                                                                                                     | What you learn                                                      | What it gives the final project         |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | --------------------------------------- |
| **U1: Think** · 6 lectures (L01–L06)     | Explain how a robot arm moves, write Python that decides which item goes where, and calculate whether an arm can reach it | Robot fundamentals, Linux, Python, images, spatial math, kinematics | The sorting plan                        |
| **U2: Move** · 7 lectures (L07–L13)      | Make a simulated arm pick an item from a known place and drop it in its bin                                               | ROS 2, robot models, Gazebo, camera topics, MoveIt 2                | The moving arm, in a simulated workcell |
| **U3: See** · 3 lectures (L14–L16)       | Use a camera image to find items anywhere on the work mat                                                                 | OpenCV, detection, image-to-robot geometry                          | The position of each item               |
| **U4: Recognise** · 3 lectures (L17–L19) | Train an AI model to tell the course's items apart                                                                        | YOLO detection, data, training, and YOLO in ROS 2                   | The class of each item                  |
| **Final project** · 1 lecture (L20)       | Join the steps into one system that sorts products and tools                                                              | Integration                                                         | The complete system                     |

#### Checkpoint 1 · Watch the two robots

Khaled Al Ahmad shows demonstration A, and Mahmoud Hamam shows demonstration B. Both robots work live, through a camera
feed:

| Demonstration                 | Robot       | What it does                                                                                                                                                       |
| ----------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A — A robot that draws       | FAIRINO FR5 | From a picture of a famous person, the arm draws a portrait in a Ghibli-inspired style with a pen. Who is it? The finished face is shown when the drawing is ready |
| B — Pick and place by colour | FAIRINO FR3 | A camera detects the colour of an object, and the arm picks the object and places it according to its colour                                                       |

![Both robots see, decide, and move. The FR5 turns a picture of a person into lines and a path for its pen. The FR3 turns a picture of objects into a place for each colour, then picks and places.](media/two-demonstrations.png)

*A simplified drawing of the two demonstrations, not the real setup.*

Both robots use ROS 2, RViz, MoveIt 2, and a camera: the same kinds of tools you will learn in this course.

Both start from a camera image. The drawing robot turns the image into a path for its pen. The pick-and-place robot uses
the image to decide where an object belongs. Demonstration B is closer to our final project, but it decides only by
colour: to it, a red screwdriver and a red box are the same. In this course, you work toward a robot that can tell them
apart.

Write **one thing you noticed** and **one thing you want to learn**.

**Expected result:** one concrete observation from the demonstrations and one learning question. A worked example is in
[practical examples, Example 1](practical-examples.md#example-1--checkpoint-1-watch-the-robots-then-connect-them-to-the-project).

#### The final project

**What:** our course goal is an AI pick-and-place system for products and tools. A camera observes objects on a table;
vision software identifies them and estimates where they are. A motion planner finds a route for the robot arm, and a
tool, such as a gripper, picks each object and places it in the correct place. You build it in simulation, on your own
laptop. The project's exact requirements are announced with the Final Project. Along the way, you learn to
build and debug the connections between perception and physical action. These skills apply to problems such as sorting,
inspection, and machine loading.

**The project pipeline:** camera → CV and YOLO → target-pose geometry → MoveIt 2 → arm with tool. Each course
unit teaches part of this pipeline.

It is the same **see, decide, move** that you saw in both robots, with one name for each part:

| Step             | Pipeline stage     | What we will learn to build                                 | Where you learn it |
| ---------------- | ------------------ | ----------------------------------------------------------- | ------------------ |
| **See**    | Camera             | Capture images of objects in the work area                  | U2, U3             |
| **See**    | CV + YOLO          | Identify objects and their classes                          | U3, U4             |
| **Decide** | Geometry           | Convert image measurements into a target pose for the robot | U1, U3             |
| **Decide** | MoveIt 2           | Plan the arm's motion to the target                         | U2                 |
| **Move**   | Arm + tool         | Pick up the object and place it in the selected destination | U2                 |

#### How the course works

- **Lectures:** short explanations, guided builds, individual tasks, and debugging.
- **Quizzes:** a short quiz on Google Classroom after each lecture.
- **Weekly tasks:** eight practical tasks during the course, done individually.
- **Final Project:** announced at the end of the lectures, with two weeks to complete it.
- **Company visits:** two practical visits; their dates are announced separately.

Beginners build foundations in U1; students who took ROS 2 Basics apply familiar tools to a larger project. You do not
need to understand every part of today's demonstrations; identifying the parts is our first step. Mechanical and
electronics ideas help us understand the system, while the practical emphasis of the course is Python, ROS 2,
simulation, and perception integration. This is not a full mechanical-design or circuit-design qualification.

**Explain it back:** describe the course to a friend in three sentences: what you will build, the steps that lead to it,
and the step you look forward to most.

**Expected result:** your sentences name the sorting robot arm and the order think, move, see, recognise, and join.

*The live lecture takes its break here, after your questions.*

### 5.2 What is a robot?

**Why:** an arm is one kind of robot. Understanding the wider idea helps you recognise what different robotic systems
share.

![Robot or not? Six cartoon candidates: a movie cyborg, a washing machine, a smart vacuum with a cat riding on it, a drone, a chess computer, and a smart speaker.](media/robot-or-not.png)

**What:** for this course, think of a robot as a programmable physical system that uses mechanisms, actuation, sensing,
and control to travel, or to handle and position objects or tools. The last part matters: a washing machine has motors,
sensors, and a program, but it does not travel, and it does not place anything. Some robots execute tightly defined
routines; others adapt their behaviour using measurements, like today's two robots, which both act on what their camera
sees. A robot does not need to look human, and it does not need a neural network to be a robot.

**How:** vote first: which of the six candidates in the picture is a robot, and why? Check each answer against the
definition above. Then take a short tour of the robot types, and see which skills it takes to build one.

#### Robot types: different ways to move and work

For each robot type below, notice what moves, where each robot works, and what task its mechanism supports.

| Robot type                   | Example use                                      | What to notice                                                                              |
| ---------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------- |
| Mobile robots                | Transport between work areas                     | The base travels across the floor and carries a payload                                     |
| Robotic manipulators         | Assembly or pick and place                       | Connected joints position and orient a tool                                                 |
| Aerial robots                | Inspection from the air                          | The whole vehicle flies; a drone uses rotors                                                |
| Humanoid and legged robots   | Manipulation or locomotion in human environments | A humanoid has a torso and arms; other examples use articulated legs for walking            |
| Marine and underwater robots | Underwater inspection                            | The vehicle operates in water and carries tools or sensors                                  |
| Medical and surgical robots  | Assist an operator with instrument positioning   | A surgical system can use several instrument arms                                           |

These labels describe a mixture of movement, environment, body form, and application. They overlap: a surgical robot
can use manipulators, and a mobile robot can carry an arm. "Collaborative" describes intended interaction and the
associated design features, not a separate joint arrangement.

Within manipulators, an **articulated arm** uses connected rotary joints. A **Cartesian / gantry** mechanism moves
along straight axes, while a **parallel / delta** mechanism uses several branches to support a moving platform. Both
robots in today's demonstrations, and our RViz example, are articulated arms.

#### The skill areas: what it takes to build a robot

A motor produces movement, while a sensor measures something such as position or distance. The controller uses a
program and measurements to issue commands. For example, a mobile robot can measure an obstacle, choose a direction,
and drive its wheels. Building that behaviour requires several kinds of engineering to work together. One person may
learn across those areas, while a team may divide them between specialists.

Mechanical structure, electronics, and software each contribute a different capability to the same robot.

| Skill area              | What you work with                                          | Example in our pick-and-place system                                       |
| ----------------------- | ----------------------------------------------------------- | -------------------------------------------------------------------------- |
| Mechanical              | Structure, joints, mounting, and tools                      | Choose a gripper that can hold the object and a layout the arm can reach   |
| Electronics             | Power, motor drives, sensors, and connections               | Supply the actuators and obtain camera and joint measurements              |
| Software and control    | Programs, feedback, communication, planning, and perception | Process images, exchange ROS 2 messages, and request robot motion          |
| Integration and testing | Interfaces, observations, and failure diagnosis             | Find whether a missed pick came from the image, coordinates, plan, or tool |

### 5.3 Meet a robot arm

#### Start with your own arm

**Try it:** stretch out your arm. In how many different ways can it move? In pairs, count from the shoulder to the
wrist. Do not count the fingers.

![Your arm has 7 degrees of freedom: shoulder 3, elbow 1, turning the palm 1, and wrist 2. This robot arm has 6. A degree of freedom, DOF, is one independent way to move.](media/your-arm-and-robot-arm.png)

This is a simple model of a real arm. How to check your count is in [practical examples, Example 2](practical-examples.md#example-2--count-the-dof-of-your-own-arm).

#### The parts of a robot arm

**Why:** we now focus on the mechanism used in our project and connect the pictures to real equipment.

**What:** a manipulator moves a tool through a chain of bodies and joints. Its base supports the mechanism, and its
tool flange provides a mounting point for an end effector. The end effector depends on the job: a gripper, a suction
tool, a pen, or another device. In demonstration A the end effector holds a pen; in demonstration B it picks objects.
The arm is only one part of a workcell; the camera, controller, fixtures, objects, and software also matter. We will
build and test the course workcell in simulation first.

Today's RViz model is the **Fairino3 V6**, the FR3 of demonstration B, supplied in the
instructor's demonstration package. It has six rotary arm joints, `j1`–`j6`, and an attached tool represented by fixed connections; the model has
no independently actuated gripper joint. The arm of demonstration A is the **FAIRINO FR5**. The
three-DOF arm in L09 is another teaching model. Keep each model's name and specifications with its own notes.

**How:** the instructor points out the parts of the arm. Identify the arm body and the mounted tool before discussing individual joints.

The parts, from base to tool: base, shoulder, upper arm, elbow, forearm, wrist, and the tool flange where a gripper or
another tool mounts.

### 5.4 Links, joints, DOF, and kinematics

**Why:** these names let us explain how a real arm moves and later describe that movement in Python and ROS 2.

**What:** a **link** is a rigid body, while a **joint** defines relative motion between neighbouring bodies. A revolute
joint rotates about an axis; a prismatic joint slides along an axis. A fixed connection allows no relative motion. An
actuator produces the motion, and a sensor such as an encoder measures it.

**Degrees of freedom (DOF)** count independent motion variables. For the simple serial arms here, each independent
revolute or prismatic joint contributes one DOF. The gripper's opening is described separately from the arm's joint
count.

**Kinematics** connects joint values to the position and orientation of the tool, without analysing forces. Forward
kinematics asks where the tool will be for given joint values; inverse kinematics asks which joint values could produce
a desired tool pose. We will calculate these relationships in L06. Today we recognise the two questions.

Each joint carries every link after it: moving a joint near the base moves the rest of the arm, while moving the last
wrist joint moves only the tool.

**How:** use the parts of the arm above to find the links and joints, look at the two kinematics questions, count the
DOF of a robot arm, then see all of it move in RViz.

#### Joint types

![Two kinds of joint. Revolute: a link turns around a pin, like a door hinge or your elbow. Prismatic: a bar slides through a sleeve, like a drawer. Each one gives one independent motion, 1 DOF.](media/revolute-and-prismatic.png)

Two joint types matter today. A **revolute** joint turns, like a door hinge or your elbow. A **prismatic** joint
slides, like a drawer. Each gives one independent motion. A fixed connection gives none. Other joint types exist; the
joint table is optional reading in [practical examples, Example 4](practical-examples.md#example-4--optional-reading-joint-types-and-the-grüblerkutzbach-equation).

#### Forward and inverse kinematics

![Two questions: forward kinematics, I know the joint angles, where is the tool? Inverse kinematics, I know where the tool must go, which joint angles take it there?](media/two-kinematics-questions.png)

**Read the image:** a check mark is something you know, and a question mark is something you want to find. On the left,
the joint angles are known and the tool position is unknown (FK). On the right, the tool position is known and the joint
angles are unknown (IK). This drawing shows position; for our arm, a full tool **pose** also includes orientation.

**Connect it to the demonstrations:** a robot that finds an object with its camera knows where the tool must go, and
needs IK to find the joint values. The drawing robot has a path of pen positions made from the portrait, and each point
on that path is again an IK question.

Use your elbow and wrist as an analogy, without trying to imitate the robot's exact mechanism. First, choose a
comfortable bent-arm shape and observe where your hand ends up (FK). Next, choose a nearby point for your hand and
adjust your arm to reach it (IK).

#### Counting DOF

In a serial arm, every link hangs from the one before it, so the DOF is simply the sum of the motions its joints allow:

| Mechanism                                     | Joints                                  | DOF         |
| --------------------------------------------- | --------------------------------------- | ----------- |
| Six-revolute arm, such as the Fairino3 V6     | Six that turn                           | **6** |
| The same arm with a tool bolted to the flange | Six that turn, and one fixed connection | **6** |
| Arm with joints R, R, P, R (SCARA-like)       | Three that turn, and one that slides    | **4** |

The bolted tool adds no freedom, so the arm's DOF does not change. A gripper whose fingers open with one command adds
one independent motion, which we describe separately from the arm's DOF.

A general equation for any mechanism, including closed-loop ones, is optional reading in
[practical examples, Example 4](practical-examples.md#example-4--optional-reading-joint-types-and-the-grüblerkutzbach-equation).

#### See it in RViz

The instructor opens the arm in RViz and moves it one joint at a time. You choose the joint, and first you predict what
will move.

**Expected result:** a joint near the base, such as `j2`, moves the whole arm after it. The last joint, `j6`, moves only
the last link and the tool.

**FK and IK in RViz:** changing a joint value and seeing the tool move illustrates FK. Requesting a nearby tool pose
with the goal marker asks the IK solver for joint values. IK finding a configuration and the planner finding a path are
separate steps. A tool pose can have several joint solutions, one, or none.

## 6. Key concepts and terminology

| Term                    | Meaning                                                                                                                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Robot                   | A programmable physical system that uses sensing and controlled actuation to travel, or to handle and position objects or tools |
| Link                    | A rigid body in the mechanism                                                                                                   |
| Joint                   | Defines the relative motion between two neighbouring links                                                                      |
| Revolute joint          | Relative rotation about one axis                                                                                                |
| Prismatic joint         | Relative translation along one axis                                                                                             |
| Fixed connection        | No relative motion; contributes zero DOF                                                                                        |
| Actuator / sensor       | Produces motion / measures a quantity                                                                                           |
| Arm DOF                 | The number of independent arm motion variables                                                                                  |
| DOF of a serial arm     | The sum of its joint freedoms: one for each joint that turns or slides                                                          |
| End effector            | The working tool, such as a gripper or a pen                                                                                    |
| Tool flange             | The mounting point for the end effector                                                                                         |
| Pose                    | Position and orientation                                                                                                        |
| Forward kinematics (FK) | Joint values → tool pose                                                                                                       |
| Inverse kinematics (IK) | Desired tool pose → possible joint values                                                                                      |

**Common errors:**

| Error                                                    | Cause                                           | Solution                                                              |
| -------------------------------------------------------- | ----------------------------------------------- | --------------------------------------------------------------------- |
| Six arm joints plus two fingers becomes eight arm DOF    | Visible parts were counted                      | Count independent joint variables and describe the gripper separately |
| A diagram's joint directions are used as real robot axes | A schematic was treated as a mechanical drawing | Use the manufacturer's axis drawing for the actual robot              |

## 7. Code examples

Not applicable: trainees write no code in this lecture. The RViz demonstration uses the instructor's
demonstration package.

## 8. Practical demonstrations

| Demonstration                                                       | When                                          | What it shows                                                                                                                                                                                     |
| ------------------------------------------------------------------- | --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A — FAIRINO FR5 portrait drawing, live through a camera            | Section 5.1 | A robot that turns a camera image of a person into a pen path and draws a Ghibli-inspired portrait: the arm, the tool (a pen), and precise, repeatable motion                                     |
| B — FAIRINO FR3 colour-based pick and place, live through a camera | Section 5.1                                   | A robot that uses a camera: the object's colour is detected, and the arm picks and places the object; what a colour-based robot cannot tell apart; the closest demonstration to the final project |
| C — Fairino3 V6 in RViz (MoveIt 2, simulated hardware)             | Sections 5.3–5.4                             | Links and joints; how moving `j2` differs from moving `j6`; FK (set joints, see the tool move) and IK (set a tool goal, get joint values)                                                     |

### Quiz 01

After the lecture, Quiz 01 opens on Google Classroom: 10 questions on this lecture, 15 minutes from when you start it,
open until L02 begins (Wednesday 2026-12-23, 6:00 PM).

### Check your understanding

1. When only a shoulder joint angle changes, which parts farther along the chain move with it?
2. What do links, joints, and DOF describe, and what extra movement might the gripper have?
3. Is starting from a desired gripper pose an FK or an IK question? Why might the pick still be impossible?

**Troubleshooting:** check in this order and stop at the first one that fails: (1) can you open the local pictures and
diagrams? (2) Ask a classmate, then the instructor, with your question visible.

## 9. Required tools and environment

**You need:** a laptop with a browser, and a notebook. No ROS 2 installation is needed for this lecture.

**What the instructors use:**

| Demonstration                 | Robot and software                                                                                                                             |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| A — portrait drawing         | FAIRINO FR5, with ROS 2 Humble, RViz, MoveIt 2, and a camera                                                                                   |
| B — pick and place by colour | FAIRINO FR3, with ROS 2 Humble, RViz, MoveIt 2, and a camera                                                                                   |
| C — the arm in RViz          | The instructor's demonstration package: the Fairino3 V6 (the FR3 of demonstration B) on simulated hardware, with ROS 2 Humble |

These are demonstration robots. The arm you work with in the course is introduced later.

## 10. References and learning resources

- [FAIRINO FR5 manufacturer page](https://fairino.com/FR/4.html): the FR5, the arm of demonstration A.
- [FAIRINO manual, version 3.9.8, robot introduction](https://fairino-doc-en.readthedocs.io/3.9.8/CobotsManual/robot_brief_introduction.html):
  optional motion-range and coordinate-system illustrations. No DH mathematics is required today.

The full list, with the [FR5 reference card](resources.md#fr5-reference-card), is in [resources](resources.md).

## 11. Summary

- The course builds one system: a camera sees objects, software identifies them and plans the motion, and an arm with a
  tool picks and places them. Every Unit adds one part of it.
- A robot is a programmable physical system that uses sensing and controlled actuation to travel, or to handle and
  position objects or tools. It does not need to look human or use AI. Building one joins mechanical, electronics,
  software and control, and integration work.
- An arm is a chain of links and joints, from the base to the tool flange and the end effector.
- For a serial arm, the DOF is the sum of its joint freedoms; a gripper's motion is described separately.
- Forward kinematics goes from joint values to the tool pose; inverse kinematics goes from a desired tool pose to joint
  values, and may have several solutions, one, or none.

**Why this matters:** this course joins mechanical understanding, electronics awareness, and software into one testable
system. The final project needs more than a detected object: the arm must reach it with a suitable tool pose and a
valid path. Keep today's notes as a reference when we store joint values in Python, describe links and joints in URDF,
and configure motion planning.

## 12. Preparation for the next lecture

**Next: L02 Linux and the developer setup** (Wednesday 2026-12-23). We will organise the course workspace, learn
the terminal commands we need, and create a Git repository.

Before L02:

1. Take **Quiz 01** on Google Classroom. It closes on Wednesday 2026-12-23 at 6:00 PM.
2. Install Linux on your laptop next to Windows (dual boot), following the video installation guide.
   Watch the whole video first, and **back up your files before you start**: a mistake during the installation can
   delete them. If you have a Mac, a work laptop, or little free space, or if you get stuck, ask before you continue.
3. Finish this sentence and keep it: "I want to build a robot that…"

---

[Course index](../../../README.md#curriculum) · **Lecture content** · [Practical examples](practical-examples.md) · [Resources](resources.md) · [Week 01 task](../tasks/weekly-task.md)
