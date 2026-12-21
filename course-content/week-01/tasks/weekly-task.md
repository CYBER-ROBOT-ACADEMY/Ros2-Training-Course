# Week 01 — Weekly Task

[Course index](../../../README.md#curriculum) · [Lecture 01](../lecture-01/lecture-content.md) · [Lecture 02](../lecture-02/lecture-content.md) · [Lecture 02 practical examples](../lecture-02/practical-examples.md) · [How to submit](../../../README.md#submitting-weekly-tasks)

| | |
|---|---|
| **Week** | Week 01 |
| **Builds on** | Lecture 02 — Linux and the Developer Setup |
| **Released** | Thursday, December 24, 2026, 08:00 AM |
| **Deadline** | Wednesday, December 30, 2026, 12:00 PM |
| **Time zone** | Jordan time (Asia/Amman) |
| **Submit** | The link to the `week-01` folder of your course repository on GitHub, through the Week 01 assignment on Google Classroom |

## Contents

- [Objective](#objective)
- [Prerequisites](#prerequisites)
- [Instructions](#instructions)
- [Deliverables](#deliverables)
- [Submission](#submission)
- [Self-validation checklist](#self-validation-checklist)

## Objective

Create a directory structure, populate it with files, and document the setup.

You practise the terminal skills of Lecture 02: creating folders and files, writing text into a file, displaying a
folder tree, and saving the output of a command to a file. Then you publish the results in your course repository on
GitHub.

## Prerequisites

- Ubuntu 24.04 LTS, running in a VMware Workstation Pro virtual machine
  ([setup guide](../lecture-02/guides/vm.md)) or as a dual boot ([dual boot guide](../lecture-02/guides/dual-boot.md)).
- The terminal exercises of Lecture 02, especially [practical examples 2–8](../lecture-02/practical-examples.md):
  `cd`, `ls`, `pwd`, `mkdir`, `touch`, `echo`, `cat`, `nano`, and `tree`.
- The `tree` command. If the terminal answers `Command 'tree' not found`, install it as the lecture's
  [Tree](../lecture-02/lecture-content.md#tree) section shows:

  ```bash
  sudo apt install tree
  ```

- A GitHub account. The [Git and GitHub guide](../lecture-02/guides/git-basics.md) explains the basic ideas.

You do not need ROS 2 for this task: the `README.md` file below only describes what the workspace is for.

## Instructions

Do steps 1–6 in the terminal of your Ubuntu system.

1. Create the following directory structure in your home directory (`~`):

   ```text
   ros2_workspace/
   ├── src/
   ├── logs/
   └── config/
   ```

2. Create a file named `README.md` in `ros2_workspace/` with the following content:

   ```text
   # ROS 2 Workspace
   This workspace is prepared for ROS 2 development.
   - Ubuntu 24.04 LTS
   - ROS 2 Jazzy Jalisco
   ```

3. Create a file named `setup_notes.txt` in the `config/` directory that contains this text:

   ```text
   Configuration files will be placed here.
   ```

4. Use the `tree` command to display the directory structure of `ros2_workspace/`.

5. Copy the output into a file named `workspace_structure.txt` in your home directory.

6. Take a screenshot of the terminal that shows the `tree ~/ros2_workspace` command and its output. In Ubuntu, press
   the **Print Screen** key, or use the screenshot button in the system menu at the top right of the screen. Ubuntu
   saves the picture in the `Pictures/Screenshots` folder of your home directory.

## Deliverables

| # | Deliverable | Where it goes in your course repository |
|---|---|---|
| 1 | The output of `tree ~/ros2_workspace` | The file `week-01/workspace_structure.txt` (from step 5), and in `week-01/README.md` |
| 2 | The contents of `~/ros2_workspace/README.md` | In `week-01/README.md` |
| 3 | The contents of `~/ros2_workspace/config/setup_notes.txt` | In `week-01/README.md` |
| 4 | The screenshot of `tree ~/ros2_workspace` in the terminal | The folder `week-01/screenshots/`, shown in `week-01/README.md` |

Put text output into `week-01/README.md` as code blocks (between two lines of three backticks, ```` ``` ````), so it
keeps its layout.

## Submission

Follow the course [submission standard](../../../README.md#submitting-weekly-tasks). For this first task, you also
create your course repository.

**1. Create your course repository (once, for the whole course).** On [GitHub](https://github.com), click **New
repository**. Name it with your full name in English, the words separated by hyphens, for example `Ahmad-Ali`. Select
**Public**, tick **Add a README file**, and click **Create repository**. Then edit its `README.md`: your full name, the
course title (*ROS 2 & AI Training Course*), one sentence about the repository, and a list of your completed weeks
with a link to each week's folder.

**2. Add the `week-01` folder.** When you finish, it looks like this:

```text
Ahmad-Ali/
├── README.md
└── week-01/
    ├── README.md
    ├── workspace_structure.txt
    └── screenshots/
        └── tree-output.png
```

`week-01/README.md` contains:

- the week number and the task title, *Week 01 — Weekly Task*;
- the requirements you completed, and the commands you used, with a short explanation of each;
- deliverables 1–3 as code blocks, and deliverable 4 as an image, for example
  `![tree output](screenshots/tree-output.png)`;
- a link to `workspace_structure.txt`;
- your validation results: the checklist below, with what you checked.

**3. Upload your files.** The simplest way is the GitHub website, from the Firefox browser inside Ubuntu, where your
files are:

1. In your repository, select **Add file → Create new file**. Type `week-01/README.md` as the name (the `/` creates the
   folder), write its content, and click **Commit changes** with a meaningful message, such as
   `Add week 01 task results`.
2. Open the `week-01` folder and select **Add file → Upload files**. Drag `workspace_structure.txt` from your home
   folder and a `screenshots` folder that contains your screenshot into the page. Write a commit message, such as
   `Add week 01 tree output and screenshot`, and click **Commit changes**. GitHub accepts files up to 25 MiB from the
   browser.

You may use Git in the terminal instead (`git clone`, `git add`, `git commit`, `git push`; see the
[Git and GitHub guide](../lecture-02/guides/git-basics.md)). GitHub does not accept your account password for
`git push`: use a [personal access token](https://docs.github.com/en/get-started/git-basics/about-remote-repositories),
and never write the token in a file of your repository.

**4. Check and submit.** Open your `week-01` folder in a private browser window, without signing in, and check that
every file and the screenshot are visible. Then submit its link, for example
`https://github.com/<username>/Ahmad-Ali/tree/main/week-01`, through the Week 01 assignment on Google Classroom before
**Wednesday, December 30, 2026, 12:00 PM** (Jordan time).

**Keep your repository safe.** It is public: anyone can read it. Do not upload passwords, access tokens, SSH private
keys, `.env` files with secrets, or personal information, and check that your screenshot shows only the terminal.

**Solutions** are not published before the deadline. After the deadline, the course team may publish a solution.

## Self-validation checklist

Check each item before you submit:

- [ ] `tree ~/ros2_workspace` shows `src`, `logs`, and `config`, the file `README.md`, and the file `setup_notes.txt`
      inside `config`.
- [ ] `cat ~/ros2_workspace/README.md` prints the four lines of step 2 exactly.
- [ ] `cat ~/ros2_workspace/config/setup_notes.txt` prints `Configuration files will be placed here.`
- [ ] `cat ~/workspace_structure.txt` prints the same tree as step 4.
- [ ] The screenshot shows the `tree ~/ros2_workspace` command and its output.
- [ ] Your repository is **Public**, is named with your full name, and has one `week-01` folder with `README.md`,
      `workspace_structure.txt`, and `screenshots/`.
- [ ] Your repository's root `README.md` has your name, the course title, a short description, and a link to
      `week-01`.
- [ ] The `week-01` link opens in a private browser window, and every file and the screenshot are visible.
- [ ] No file or screenshot contains a password, a token, or other private information.
- [ ] You submitted the `week-01` link on Google Classroom before the deadline.

---

<sub>Based on the *Final Comprehensive Task* of the workshop *Linux Basics for ROS 2 Development* by the Cyber Robot
Team (Apache License 2.0; see the [Lecture 02 resources](../lecture-02/resources.md#credits-and-license)). Changed for
this course: the requirements are kept; the wording, the prerequisites, the schedule, the submission instructions,
and the checklist were added or clarified.</sub>

[Course index](../../../README.md#curriculum) · [Lecture 01](../lecture-01/lecture-content.md) · [Lecture 02](../lecture-02/lecture-content.md) · [Lecture 02 practical examples](../lecture-02/practical-examples.md) · [How to submit](../../../README.md#submitting-weekly-tasks)
