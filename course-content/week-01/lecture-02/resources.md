# Lecture 02 — Linux and the developer setup: resources

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · [Practical examples](practical-examples.md) · **Resources**

All references of Lecture 02 in one list, each link once. The lecture and its guides keep their own reference lists as
well.

**Link status** was checked automatically on 2026-12-21. *Opens* means the page answered normally. *Not confirmed* means
the site refused the automated check or did not answer; the link may still work in your browser.

## Environment setup and installation

| Resource | Used for | Link status |
|---|---|---|
| [**VMware and Ubuntu Installation — Video Walkthrough**](https://drive.google.com/drive/folders/1MpY06MgIxxAhx13vbqUw_ZD43AExQ-NG?usp=drive_link) (Google Drive) | Screen recording by Khaled Al Ahmad, the lecturer of Lecture 02: VMware Workstation Pro, Ubuntu, VS Code, and Python. It covers VMware, not VirtualBox. The recording installs Ubuntu 22.04 (and shows Python 3.10); install Ubuntu 24.04 LTS (Python 3.12) instead | Opens without signing in; video playback not checked |
| [Download Ubuntu Desktop](https://ubuntu.com/download/desktop) | The Ubuntu 24.04 LTS ISO for a dual boot or a virtual machine | Opens |
| [Ubuntu 24.04 LTS (Noble Numbat) releases](https://releases.ubuntu.com/24.04/) | All Ubuntu 24.04 desktop ISO releases | Opens |
| [Rufus](https://rufus.ie) | Making the bootable USB drive for a dual boot ([dual boot guide](guides/dual-boot.md)) | Opens |
| [VirtualBox downloads](https://www.virtualbox.org/wiki/Downloads) | Installing Oracle VirtualBox ([VirtualBox guide](guides/vm.md)) | Opens |
| [VirtualBox user manual](https://www.virtualbox.org/manual/) | VirtualBox reference | Opens |
| [VMware Fusion and Workstation](https://www.vmware.com/products/desktop-hypervisor/workstation-and-fusion) | The vendor's official page for VMware Workstation Pro | Opens |
| [TechSpot — VMware Workstation Pro for Windows](https://www.techspot.com/downloads/189-vmware-workstation-for-windows.html) | The download used in the video: VMware Workstation Pro without a Broadcom account. TechSpot is a third-party download site, not the vendor | Not confirmed (automated check refused) |

## Ubuntu, Linux, and the terminal

| Resource | Used for | Link status |
|---|---|---|
| [The Linux command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners) | Ubuntu's own terminal tutorial | Opens |
| [Linux Cheat Sheet](https://drive.google.com/file/d/1vddIJlermV-xZ7TZ8eSUCvzHKv_Poj2A/view) (PDF, Google Drive) | The workshop's command cheat sheet | Opens without signing in |
| [The Linux Command Line](http://linuxcommand.org/tlcl.php) | A free book on the shell | Opens |
| [Linux Journey](https://linuxjourney.com/) | Interactive Linux lessons | Not confirmed (now redirects to labex.io, which refused the automated check) |
| [Ubuntu documentation](https://help.ubuntu.com) | Official Ubuntu help | Not confirmed (the server was unavailable during the check) |

## Git and GitHub

| Resource | Used for | Link status |
|---|---|---|
| [Git documentation](https://git-scm.com/doc) | Reference for every Git command | Opens |
| [Pro Git book](https://git-scm.com/book/en/v2) | A complete free book on Git | Opens |
| [GitHub Docs](https://docs.github.com) | Using GitHub | Opens |
| [Git cheat sheet](https://education.github.com/git-cheat-sheet-education.pdf) (PDF) | Quick reference from GitHub Education | Opens |
| [Learn Git Branching](https://learngitbranching.js.org) | Visual, interactive branching practice | Opens |
| [GitHub Skills](https://skills.github.com) | Hands-on courses on GitHub | Opens |
| [Git-it](https://github.com/jlord/git-it-electron) | A desktop app for learning Git offline | Opens |
| [Markdown Guide](https://www.markdownguide.org) | Writing README files | Opens |
| [Writing on GitHub](https://docs.github.com/en/get-started/writing-on-github) | GitHub's Markdown | Opens |

The [Git and GitHub guide](guides/git-basics.md#video-tutorials) also names three video tutorials, by freeCodeCamp,
Programming with Mosh, and Traversy Media; the workshop gives no links for them.

## Python and development tools

| Resource | Used for | Link status |
|---|---|---|
| [Visual Studio Code](https://code.visualstudio.com/) | Downloading VS Code | Opens |
| [Visual Studio Code on Linux](https://code.visualstudio.com/docs/setup/linux) | Installing VS Code on Ubuntu: the lecture installs the `.deb` package; the video uses `sudo snap install code --classic` | Opens |
| [Python 3.12 documentation](https://docs.python.org/3.12/) | Python reference; Python 3.12 is the default in Ubuntu 24.04 | Opens |
| [venv — Creation of virtual environments](https://docs.python.org/3.12/library/venv.html) | `python3-venv` and virtual environments | Opens |

## ROS 2

ROS 2 is used from Unit 2; see the course note in the lecture before you install it.

| Resource | Used for | Link status |
|---|---|---|
| [ROS 2 documentation (Jazzy)](https://docs.ros.org/en/jazzy/) | The official documentation | Opens |
| [ROS 2 installation](https://docs.ros.org/en/jazzy/Installation.html) | The official installation page that the lecture refers to | Opens |
| [ROS 2 installation on Ubuntu (deb packages)](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) | Installing ROS 2 on Ubuntu | Opens |
| [ROS 2 tutorials](https://docs.ros.org/en/jazzy/Tutorials.html) | Learning ROS 2 | Opens |
| [ROS 2 Cheat Sheet](https://drive.google.com/file/d/1vlimFy3CSk26AfZjB73rtG6GKqPZVUT9/view) (PDF, Google Drive) | The workshop's ROS 2 cheat sheet | Opens without signing in |

## Community support

| Resource | Used for | Link status |
|---|---|---|
| [ROS Discourse](https://discourse.ros.org/) | The ROS community forum | Opens (now redirects to discourse.openrobotics.org) |
| [ROS Answers](https://answers.ros.org/) | ROS questions and answers | Opens |
| [Ubuntu Forums](https://ubuntuforums.org) | Ubuntu community help | Not confirmed (the site could not be reached during the check) |

The VirtualBox guide also recommends Stack Overflow, with the tags `ros2`, `ubuntu`, or `virtualbox`.

## Credits and license

The lecture content, the three guides, the task, the reference solutions, and the screenshots come from the workshop
*Linux Basics for ROS 2 Development*, developed by the Cyber Robot Team. The workshop's license notice, unchanged:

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

The lecture keeps the workshop's own [License](lecture-content.md#-license) and
[Cyber Robot Team](lecture-content.md#-cyber-robot-team) sections. The VMware video walkthrough is a screen recording by
Khaled Al Ahmad. The screenshots show the interfaces of third-party software, such as Windows, Ubuntu, Rufus, and the VS
Code Marketplace; those products and their logos belong to their owners.

**Changes made for this course:**

- The workshop files were organised into this folder: the README became `lecture-content.md`, the guides moved to
  `guides/`, and files and images were renamed to lowercase names. The images themselves are unchanged.
- Each file received navigation links, and the lecture received a course header, a setup section, a learning-materials
  index, and a rebuilt table of contents. The original table of contents named sections that do not exist and left out
  most of the lecture.
- Notes added for this course are marked **Course note** or appear as safety notes in the dual boot guide; the original
  text is kept.
- The VMware video walkthrough was added to the lecture, the VirtualBox guide, the dual boot guide, and this page.
- The title of the task file was corrected from "Final Comprehensive Task — Solution" to "Final Comprehensive Task".

---

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · [Practical examples](practical-examples.md) · **Resources**
