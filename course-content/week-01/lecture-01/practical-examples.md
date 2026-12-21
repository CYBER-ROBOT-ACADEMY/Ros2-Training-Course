# Lecture 01 — Robot fundamentals: practical examples

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · **Practical examples** · [Resources](resources.md) · [Week 01 task](../tasks/weekly-task.md)

Trainees write no code in this lecture. These examples are observation and reasoning activities; each has an expected
result and a way to check it. Examples 1–3 are done in the lecture; Example 4 is optional reading.

## Example 1 — Checkpoint 1: watch the robots, then connect them to the project

**Example description:** the trainee watches the two live demonstrations (FAIRINO FR5 portrait drawing; FAIRINO FR3
colour-based pick and place), notes what they saw, and later connects it to the five stages of the project pipeline.
Supports learning objective 1.

**Required files or packages:** the pipeline table in
[lecture content, section 5.1, *The final project*](lecture-content.md#the-final-project); the live camera stream (or its
recording); a text editor or paper.

**Step-by-step implementation:**

| Step | Action | Expected result |
|---|---|---|
| 1 | Watch the FR5 draw, and guess who the person is | The trainee can say what the robot does with the picture: it turns it into a path for the pen |
| 2 | Watch one run of the FR3 without explanation, then one with the camera view explained | The trainee can say what decides where an object goes: its colour |
| 3 | Look at two different objects of the same colour, and predict what the FR3 does | Both are the same to the robot, because it decides by colour |
| 4 | Write one thing you noticed and one thing you want to learn | One concrete observation and one learning question |
| 5 | With the final project, match demonstration B to the five stages of the pipeline | Each stage (camera, CV + YOLO, geometry, MoveIt 2, arm + tool) is linked to something seen or to something still to learn |

**Expected output:** notes such as: "The FR3 put every red object in the same place, even when the objects were
different. I want to learn how a robot can tell a screwdriver from a box." Describe the actual action you saw; for
self-study with only the image, say that the answer is based on the illustration.

**Verification instructions:** the instructor reads two or three answers from the chat. A correct answer has (1) one
concrete observation from a demonstration and (2) one learning question. After the final project is presented, the
trainee can also give the link from camera input, through software, to robot action.

**Tested environment and code status:** not applicable (no code).

## Example 2 — Count the DOF of your own arm

**Example description:** in pairs, trainees count the independent motions of a human arm, then compare it with a robot
arm. Supports learning objective 3.

**Required files or packages:** none; your own arm, and the table in [lecture content, section 5.4, *Counting DOF*](lecture-content.md#counting-dof).

**Step-by-step implementation:**

| Step | Action | Expected result |
|---|---|---|
| 1 | Move only your shoulder: forward and back, out to the side, and turning the upper arm | 3 motions |
| 2 | Move only your elbow: bend and straighten | 1 motion |
| 3 | Turn your palm up and down, with the elbow still | 1 motion |
| 4 | Move only your wrist: up and down, then side to side | 2 motions |
| 5 | Add them | 3 + 1 + 1 + 2 = 7 |
| 6 | Compare with a six-revolute arm, such as the Fairino3 V6 | The robot arm has 6, one for each joint that turns |
| 7 | Decide whether a gripper that opens with one command changes the arm's DOF | No: it adds one independent motion, described separately from the arm, like your fingers |

**Expected output:** 7 for the human arm in this simplified model, 6 for the robot arm, and one sentence on why the
gripper is counted separately.

**Verification instructions:** each motion must be possible while the others stay still; if not, it was counted twice.
The count of 7 is a simplified model of the human arm, checked by adding the motions above.

**Tested environment and code status:** not applicable (no code).

## Example 3 — FK and IK in RViz (instructor demonstration)

**Example description:** the instructor shows forward and inverse kinematics on the Fairino3 V6 model. Trainees watch
and describe what moves. Supports learning objectives 2 and 3.

**Required files or packages:** the instructor's demonstration package, built and launched by the instructor.

**Step-by-step implementation:**

| Step | Action | Expected result |
|---|---|---|
| 1 | The instructor changes `j2` slightly in the goal state | Every link after `j2` moves, and the tool moves far |
| 2 | The instructor restores the goal, then changes only `j6` | Only the last link and the tool turn |
| 3 | The instructor moves the goal marker to a nearby tool pose | The IK solver returns joint values, or reports that none was found |
| 4 | The instructor plans and executes to a named target (`pos1` or `pos2`) | A successful plan is shown, and the arm follows it on simulated hardware |

**Expected output:** trainees can say which links move for `j2` and for `j6`, and which step was FK (setting joints)
and which was IK (setting a tool goal).

**Verification instructions:** ask trainees to say, from what they saw, what moves when only the shoulder joint turns
and when only the last wrist joint turns; a correct answer says that a joint near the base carries all the links after
it, while the last wrist joint moves only the tool.

**Tested environment and code status:** the instructor's demonstration runs on ROS 2 Humble, on simulated hardware.
Trainees do not run it in this lecture.

## Example 4 — Optional reading: joint types and the Grübler–Kutzbach equation

**Example description:** for trainees who want more. It is not needed for Quiz 01 or for the next lectures. The trainee
applies a general equation to three mechanisms and sees why a bolted tool adds no DOF.

**Required files or packages:** the joint table and the equation below.

| Joint type | Letter | Freedom **f** |
|---|---|---|
| Revolute | R | 1 |
| Prismatic | P | 1 |
| Screw | H | 1 |
| Cylindrical | C | 2 |
| Hooke | T | 2 |
| Spherical | S | 3 |
| Planar | E | 3 |

The first two rows are the joints of the lecture: a revolute joint rotates and a prismatic joint slides; each has one
independent motion. The remaining rows show that other joint types exist. You do not need to memorise them. A fixed
connection, not shown in this table, adds zero relative-motion DOF.

The joint table gives each joint type a freedom **f**: the number of independent motions it allows between the two
links it connects. To find the DOF of a whole mechanism, count its links and joints and use the
**Grübler–Kutzbach equation**:

```text
DOF = 6 (N − 1 − J) + Σ f_i
```

- **N** is the number of links, counting the fixed base as one link.
- **J** is the number of joints.
- **f_i** is the freedom of joint *i* from the table: R, P, and H = 1; C and T = 2; S and E = 3; a fixed connection = 0.
- **6** is the number of freedoms of a rigid body in space. For a mechanism that moves only in a plane, use 3.

Why it works: each of the N − 1 moving links starts with 6 freedoms, and each joint removes 6 − f_i of them. So
DOF = 6 (N − 1) − Σ (6 − f_i), which simplifies to the equation above.

In a serial arm every link hangs from the one before it, so J = N − 1. The first term becomes zero, and the DOF is
simply the sum of the joint freedoms. A closed-loop mechanism, such as a parallel robot, has J ≥ N, and then the first
term matters.

| Mechanism | N | J | Joint freedoms | DOF |
|---|---|---|---|---|
| Six-revolute arm, such as the Fairino3 V6 | 7 (base + 6 links) | 6 | six R: Σ f = 6 | 6 × (7 − 1 − 6) + 6 = **6** |
| The same arm with a tool bolted to the flange | 8 | 7 | six R and one fixed joint: Σ f = 6 | 6 × (8 − 1 − 7) + 6 = **6** |
| Arm with joints R, R, P, R (SCARA-like) | 5 | 4 | Σ f = 4 | 6 × (5 − 1 − 4) + 4 = **4** |

The bolted tool adds a link and a joint but no freedom, so the arm's DOF does not change. The equation counts links and
joints only. Special geometry, such as parallel joint axes, can change the real result, so check a surprising answer
against the motion you observe.

**Step-by-step implementation:**

| Step | Action | Expected result |
|---|---|---|
| 1 | For a six-revolute arm, count N (with the base) and J | N = 7, J = 6 |
| 2 | Add the joint freedoms | Σ f = 6 (six R joints, 1 each) |
| 3 | Apply DOF = 6 (N − 1 − J) + Σ f | 6 × 0 + 6 = 6 |
| 4 | Bolt a tool to the flange: recount | N = 8, J = 7 (one fixed joint, f = 0), Σ f = 6, DOF = 6 |
| 5 | Repeat for an R, R, P, R arm (SCARA-like) | N = 5, J = 4, Σ f = 4, DOF = 4 |

**Expected output:** the three results 6, 6, and 4, and a one-sentence explanation of why the bolted tool does not
change the arm's DOF.

**Verification instructions:** compare with the table above. For a serial arm the answer must equal the sum of the joint
freedoms (because J = N − 1); a different answer means N or J was miscounted.

**Tested environment and code status:** not applicable (no code).

---

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · **Practical examples** · [Resources](resources.md) · [Week 01 task](../tasks/weekly-task.md)
