# Lecture 02 — Linux and the developer setup: practical examples

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · **Practical examples** · [Resources](resources.md)

Every hands-on activity of Lecture 02, in the order of the lecture. Each entry links to the full explanation in the
[lecture content](lecture-content.md); the commands and expected results come from the workshop material.

**About code examples:** this lecture has no separate code files. Its practical work is terminal commands, which you type
yourself in the exercises below.

**Before you start:** Ubuntu 24.04 is installed and you can open a terminal (see
[Before this lecture: set up Ubuntu 24.04](lecture-content.md#before-this-lecture-set-up-ubuntu-2404)). Do the exercises
in your home folder. Run them in order: Practical Practise 2 starts from the result of Practical Practise 1.

| # | Activity | Kind | Reference solution |
|---|---|---|---|
| 1 | [Open the terminal](#1--open-the-terminal) | Setup check | — |
| 2 | [Navigate with `cd`, `ls`, and `pwd`](#2--navigate-with-cd-ls-and-pwd) | Terminal exercise | — |
| 3 | [Create, write, read, and edit files](#3--create-write-read-and-edit-files) | Terminal exercise | — |
| 4 | [Build `test_workspace`](#4--build-test_workspace) | Worked example | — |
| 5 | [Practical Practise 1: `project_workspace`](#5--practical-practise-1-project_workspace) | Practice | [Solution](solutions/practical-practise-1-solution.md) |
| 6 | [Copy, move, rename, and delete](#6--copy-move-rename-and-delete) | Terminal exercise and worked example | — |
| 7 | [Practical Practise 2: organise `project_workspace`](#7--practical-practise-2-organise-project_workspace) | Practice | [Solution](solutions/practical-practise-2-solution.md) |
| 8 | [Show a folder tree with `tree`](#8--show-a-folder-tree-with-tree) | Terminal exercise | — |
| 9 | [View permissions](#9--view-permissions) | Terminal exercise | — |
| 10 | [Check your developer tools](#10--check-your-developer-tools) | Setup check | — |
| 11 | [Final Comprehensive Task](#11--final-comprehensive-task) | Task | [Solution](solutions/final-comprehensive-task-solution.md) |
| 12 | [Git mini practice task](#12--git-mini-practice-task) | Practice | — |

Try each exercise yourself before you open its solution.

---

## 1 · Open the terminal

**Purpose:** confirm that you can reach the command line, the tool you use for the rest of the course.
**Lecture section:** [Dual Boot Setup](lecture-content.md#-dual-boot-setup) (the terminal test at its end).
**Prerequisites:** Ubuntu 24.04 installed.

**Do:** press `Ctrl + Alt + T`, or open the application menu and search for "Terminal".

**Expected result:** a prompt such as `username@hostname:~$`.

## 2 · Navigate with `cd`, `ls`, and `pwd`

**Purpose:** move between folders and see where you are.
**Lecture section:** [cd, ls, pwd](lecture-content.md#cd-ls-pwd).
**Prerequisites:** exercise 1.

```bash
cd Documents
cd ..
cd ~
ls
ls -l
ls -la
pwd
```

Also try TAB completion: type `cd Doc` and press `Tab` twice.

**Expected result:** `pwd` prints your home folder, for example `/home/username`. `ls -la` also lists the hidden files,
whose names start with a dot. TAB completion shows `Documents`, and one more `Tab` completes the name.

## 3 · Create, write, read, and edit files

**Purpose:** practise `mkdir`, `touch`, `echo`, `cat`, and `nano`.
**Lecture section:** [mkdir, touch, echo, cat, nano](lecture-content.md#mkdir-touch-echo-cat-nano).
**Prerequisites:** exercise 2.

```bash
cd ~
mkdir linux_practice
cd linux_practice
pwd
touch notes.txt
ls
echo "Linux is used for ROS 2 development" > notes.txt
cat notes.txt
nano notes.txt
```

In `nano`, add a line, then press `Ctrl + O`, `Enter` to save and `Ctrl + X` to exit.

**Expected result** (checked by running the commands): `pwd` prints `/home/username/linux_practice`, `ls` shows
`notes.txt`, and `cat` prints `Linux is used for ROS 2 development`.

## 4 · Build `test_workspace`

**Purpose:** combine `mkdir`, `touch`, `echo`, `cat`, and `nano` to build a small project.
**Lecture section:** [Example](lecture-content.md#example), after `nano`.
**Prerequisites:** exercise 3.

```bash
mkdir -p test_workspace/src/{c++,python} test_workspace/docs
touch test_workspace/readme.md
touch test_workspace/src/c++/example.cpp
touch test_workspace/src/python/example.py
cd test_workspace
```

Then fill and read the files with the `echo`, `cat`, and `nano` commands of the lecture section.

**Expected result:** the structure shown in the lecture, `4 directories, 3 files`: `docs`, `readme.md`, and `src` with
`c++/example.cpp` and `python/example.py`.

## 5 · Practical Practise 1: `project_workspace`

**Purpose:** build a folder structure on your own.
**Lecture section:** [Practical Practise 1](lecture-content.md#practical-practise-1).
**Prerequisites:** exercises 3 and 4.

**Do:** create the `project_workspace` structure shown in the lecture (`notes`, `main.txt`, `code/java/Hello.java`,
`code/bash/script.sh`), then add `"This is the main project file"` to `main.txt` and `'public class Hello {}'` to
`Hello.java`.

**Expected result:** `4 directories, 3 files`, as in the lecture.
**Reference solution:** [Practical Practise 1 — Solution](solutions/practical-practise-1-solution.md).

## 6 · Copy, move, rename, and delete

**Purpose:** practise `cp`, `mv`, and `rm`, and absolute and relative paths.
**Lecture section:** [cp, mv, rm](lecture-content.md#cp-mv-rm), and its [Example](lecture-content.md#example-1).
**Prerequisites:** exercise 3 (`~/linux_practice`) and exercise 4 (`test_workspace`).

```bash
cd ~/linux_practice
cp notes.txt notes_backup.txt
ls
mv notes_backup.txt backup_notes.txt
ls
touch temp.txt
ls
rm temp.txt
ls
```

**Expected result** (checked by running the commands): `notes_backup.txt` appears, is renamed to `backup_notes.txt`, and
`temp.txt` appears and then disappears.

> [!CAUTION]
> `rm` deletes permanently: there is no recycle bin or undo. In the lecture's example, `rm -r folder_name` deletes a
> folder and everything in it; replace `folder_name` with a real folder only when you mean it.

## 7 · Practical Practise 2: organise `project_workspace`

**Purpose:** use `cp`, `mv`, and `rm` on the structure from Practical Practise 1.
**Lecture section:** [Practical Practise 2](lecture-content.md#practical-practise-2).
**Prerequisites:** exercise 5.

**Do:** copy `main.txt` and `Hello.java` into `notes`; move `script.sh` into `notes` and rename it `backup.sh`; then
delete the copied `Hello.java` and `backup.sh` from `notes`. Do not delete the original `code/java/Hello.java`.

**Expected result** (check with `ls`): `notes` contains only `main.txt`; `code/java/Hello.java` still exists; `main.txt`
still exists in the main folder.
**Reference solution:** [Practical Practise 2 — Solution](solutions/practical-practise-2-solution.md).

## 8 · Show a folder tree with `tree`

**Purpose:** display a folder structure.
**Lecture section:** [Tree](lecture-content.md#tree).
**Prerequisites:** exercise 5; installing a package needs your password.

```bash
sudo apt install tree
tree
tree project_workspace
```

**Expected result:** `tree project_workspace` draws the folder structure of `project_workspace`.

## 9 · View permissions

**Purpose:** read the permissions of a file.
**Lecture section:** [Permissions (Concept Only)](lecture-content.md#permissions-concept-only).
**Prerequisites:** exercise 3.

```bash
ls -l
```

**Expected result:** one line per file that starts with its permissions, such as
`-rw-r--r-- 1 username username 1234 Jan 15 10:30 file.txt` in the lecture's example.

## 10 · Check your developer tools

**Purpose:** confirm that the tools of the lecture are installed.
**Prerequisites:** the installations in the lecture sections below.

| Tool | Lecture section | Command | Expected result |
|---|---|---|---|
| VS Code | [Install VS Code From Terminal](lecture-content.md#install-vs-code-from-terminal) | `code --version` | A version number, commit hash, and architecture |
| ROS 2 (when you install it) | [ROS 2 Jazzy Jalisco Installation](lecture-content.md#ros-2-jazzy-jalisco-installation) | `source /opt/ros/jazzy/setup.bash`, then `ros2 --help` | A list of ROS 2 commands |
| ROS 2 in every terminal | [Setup ROS 2 Environment](lecture-content.md#setup-ros-2-environment) | `echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc`, then `source ~/.bashrc` | `ros2` works in each new terminal |

ROS 2 is used from Unit 2; see the course note in the lecture before you install it.

## 11 · Final Comprehensive Task

**Purpose:** bring the lecture together: folders, files, `tree`, and redirecting output to a file.
**Task:** [Final Comprehensive Task](tasks/final-comprehensive-task.md).
**Prerequisites:** exercises 2–8.

**Expected result:** the items listed under *Submission* in the task: the output of `tree ~/ros2_workspace`, the
contents of `~/ros2_workspace/README.md` and `~/ros2_workspace/config/setup_notes.txt`, and a picture of the `tree`
output in the terminal.
**Reference solution:** [Final Comprehensive Task — Solution](solutions/final-comprehensive-task-solution.md). Review it
only after attempting the task yourself.

## 12 · Git mini practice task

**Purpose:** practise the Git workflow: branch, stage, commit, push, and pull request.
**Guide section:** [Mini Practice Task](guides/git-basics.md#mini-practice-task) in the Git and GitHub guide.
**Prerequisites:** Git installed and configured ([First-Time Setup](guides/git-basics.md#first-time-setup)), a GitHub
account, and a repository you may push to. The URL `https://github.com/your-course/project.git` in the guide is an
example: use the URL of your own practice repository.

**Expected result:** a new branch, `feature/login-page`, pushed to GitHub, with a pull request opened from it.

---

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · **Practical examples** · [Resources](resources.md)
