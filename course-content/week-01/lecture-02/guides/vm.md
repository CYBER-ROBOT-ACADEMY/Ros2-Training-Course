# Ubuntu 24.04 LTS — VMware Workstation Pro Setup Guide

[Course index](../../../../README.md#curriculum) · [Lecture content](../lecture-content.md) · [Practical examples](../practical-examples.md) · [Resources](../resources.md) · [Week 01 task](../../tasks/weekly-task.md)

This guide sets up the computer you use for the whole course: Ubuntu 24.04 LTS in a virtual machine (VM) of
VMware Workstation Pro, with the development tools of Lecture 02. Follow it from start to finish; each section ends
with a result you can check.

> [!TIP]
> **Video walkthrough:** [**VMware and Ubuntu Installation — Video Walkthrough**](https://drive.google.com/drive/folders/1MpY06MgIxxAhx13vbqUw_ZD43AExQ-NG?usp=drive_link)
> (Google Drive), recorded by Khaled Al Ahmad. It shows the VMware screens on Windows. It was recorded with an older
> VMware version and Ubuntu 22.04, so use it to see the screens and follow this guide for versions and settings.
> [Section 14](#14-video-walkthrough) lists the differences.

Prefer Ubuntu directly on your laptop? Use the [dual boot guide](dual-boot.md) instead. You need only one of the two.

## Table of contents

1. [Overview and learning objective](#1-overview-and-learning-objective)
2. [Supported host operating systems and processor architectures](#2-supported-host-operating-systems-and-processor-architectures)
3. [Hardware and storage requirements](#3-hardware-and-storage-requirements)
4. [Required software and official download links](#4-required-software-and-official-download-links)
5. [VMware Workstation Pro installation](#5-vmware-workstation-pro-installation)
6. [Ubuntu 24.04 LTS ISO preparation and verification](#6-ubuntu-2404-lts-iso-preparation-and-verification)
7. [Virtual machine creation and configuration](#7-virtual-machine-creation-and-configuration)
8. [Ubuntu installation](#8-ubuntu-installation)
9. [Initial Ubuntu configuration and system updates](#9-initial-ubuntu-configuration-and-system-updates)
10. [VMware guest tools and desktop integration](#10-vmware-guest-tools-and-desktop-integration)
11. [Development environment preparation](#11-development-environment-preparation)
12. [Environment validation checklist](#12-environment-validation-checklist)
13. [Common problems and troubleshooting](#13-common-problems-and-troubleshooting)
14. [Video walkthrough](#14-video-walkthrough)
15. [Official documentation and additional resources](#15-official-documentation-and-additional-resources)

---

## 1. Overview and learning objective

**Learning objective:** by the end of this guide you have an Ubuntu 24.04 LTS virtual machine that is up to date,
works smoothly with your computer, has the course's development tools, and is saved in a snapshot that you can return
to at any time.

```text
Your computer (the host: Windows or Linux, x86-64)
  └── VMware Workstation Pro (the hypervisor)
        └── Virtual machine (the guest): Ubuntu 24.04 LTS
              └── Development tools: Git, Python 3.12, build tools, VS Code
                    └── ROS 2 Jazzy Jalisco (installed later in the course)
```

| Term | Meaning |
|---|---|
| **Host** | Your physical computer and its operating system |
| **Guest** | The operating system inside the virtual machine: Ubuntu |
| **Hypervisor** | The program that creates and runs virtual machines: VMware Workstation Pro |
| **ISO** | A single file that contains the Ubuntu installation disc |
| **Snapshot** | A saved state of the virtual machine that you can return to |

**Why a virtual machine?** Your own operating system stays untouched, a snapshot lets you undo a broken setup in
minutes, and everyone in the course works on the same Ubuntu version. The cost is speed: a VM shares your computer's
memory and processor, so it is slower than Ubuntu installed directly.

**Why Ubuntu 24.04 LTS?** ROS 2 Jazzy Jalisco, the ROS 2 version this course material uses, is built for Ubuntu 24.04
(Noble Numbat), and 24.04 is a long-term support (LTS) release.

**Plan about two hours,** most of it for downloads and installation.

## 2. Supported host operating systems and processor architectures

VMware Workstation Pro runs on **64-bit Windows and Linux** computers with an **Intel or AMD (x86-64)** processor. Find
your computer in the table:

| Your computer | What to do |
|---|---|
| Windows PC or laptop with an Intel or AMD processor | Follow this guide. |
| Linux PC with an Intel or AMD processor | Follow this guide; [section 5](#5-vmware-workstation-pro-installation) has the Linux installation command. |
| Mac with an Apple silicon processor (M1 or newer) | Workstation Pro does not run on a Mac. Read the note below. |
| Mac with an Intel processor | Workstation Pro does not run on a Mac. VMware's Mac product is VMware Fusion Pro; this guide does not cover it step by step. Ask your instructor. |
| Windows PC with an ARM processor (for example Snapdragon) | Not supported: Workstation Pro needs an x86-64 processor. Ask your instructor. |
| Chromebook or tablet | Not supported. Ask your instructor. |

**Check your computer:**

- **Windows:** open **Settings → System → About**. *System type* must say **64-bit operating system, x64-based
  processor**. *Processor* gives your processor's name.
- **Linux:** run `uname -m`. The answer must be `x86_64`.

**Your processor's age matters.** Workstation Pro 26H2, the newest release in December 2026, requires an Intel or AMD
processor **launched in 2017 or later** with hardware virtualization (Intel VT-x or AMD-V). Earlier releases, up to
26H1, listed processors launched in 2011 or later. If your processor is older than 2017 (search its name on Intel's or
AMD's website), ask your instructor before you install.

**Supported host versions:** Broadcom keeps the current list of supported Windows and Linux versions in its knowledge
base, linked from [Supported host operating systems](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/introduction-and-system-requirements/host-system-requirements-for-workstation-pro/supported-host-operating-systems.html).
VMware's product page names Windows 11, and Ubuntu, Fedora, Debian, Red Hat Enterprise Linux, and SUSE, as host
systems.

> [!IMPORTANT]
> **Apple silicon Macs (M1 and newer).** VMware Fusion Pro, VMware's free Mac product, runs only **ARM64** operating
> systems on these Macs. The x86-64 (`amd64`) Ubuntu image of this guide will not run there. Ubuntu 24.04 has an
> official [ARM64 desktop image](https://cdimage.ubuntu.com/ubuntu/releases/noble/release/), and ROS 2 Jazzy supports
> Ubuntu 24.04 on ARM64, but the steps, screens, and some software differ from this guide. Talk to your instructor
> before you start.

## 3. Hardware and storage requirements

**The official minimums** are low, and they are not enough for this course:

| Source | Requirement |
|---|---|
| VMware Workstation Pro 26H2 (host) | 64-bit x86 Intel or AMD processor launched in 2017 or later, with VT-x or AMD-V; 2 GB of RAM minimum, 4 GB or more recommended; about 2.5 GB of disk space for the program, plus space for each virtual machine |
| Ubuntu 24.04 Desktop (guest) | 2 GHz dual-core processor, 4 GB of RAM, 25 GB of disk space, as listed on Ubuntu's download page for 24.04 |

**Course recommendations.** These are this course's recommendations, **not official VMware or Ubuntu requirements**.
They describe the computer that runs both your own operating system and the virtual machine:

| Component | Minimum | Recommended | Preferred |
|---|---|---|---|
| RAM | 8 GB | 16 GB | 32 GB |
| CPU | 4 cores | 6–8 cores | 8+ cores |
| Free storage | 60 GB | 100 GB | 150+ GB |
| Storage type | SSD | SSD | NVMe SSD |
| Architecture | x86-64 | x86-64 | x86-64 |

- **Minimum** is enough for the foundational lectures: the terminal, Python, Git, and VS Code. It may be too slow for
  the advanced work with Gazebo, RViz, MoveIt 2, and AI.
- **Recommended** is what we suggest for the full course.
- **Preferred** gives room for simulation-heavy activities.

No specification guarantees a level of simulation performance; it depends on your exact hardware, so test it.

**What each item means:**

- **Hardware virtualization (Intel VT-x or AMD-V)** must be turned on. On Windows, open **Task Manager → Performance →
  CPU** and look for *Virtualization: Enabled*. On Linux, `grep -E -c '(vmx|svm)' /proc/cpuinfo` must print a number
  greater than `0`. If it is off, turn it on in your computer's BIOS/UEFI settings ([section 13](#13-common-problems-and-troubleshooting)).
- **RAM and cores** are shared: what you give the VM is taken from your own system while the VM runs.
  [Section 7](#7-virtual-machine-creation-and-configuration) shows how much to give.
- **Storage:** keep the VM on an SSD; on a hard disk it is very slow. The VM's disk file grows as you install software,
  and snapshots need extra space, so keep free space on top of the VM's disk size.
- **Graphics:** integrated graphics (Intel or AMD) are enough. The VM uses a **virtual** graphics card: it does not see
  your real graphics card, so NVIDIA CUDA does not work inside the VM, even with a dedicated NVIDIA card. On a Windows
  host, Workstation Pro requires a graphics card that supports DirectX 11.1 or later.
- **Internet:** you download about 6 GB for Ubuntu, a few hundred megabytes for VMware, and more for updates and tools.

## 4. Required software and official download links

| Software | Where to get it | Notes |
|---|---|---|
| VMware Workstation Pro | [Broadcom Support Portal, free downloads](https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware%20Workstation%20Pro&freeDownloads=true) | Free for personal, educational, and commercial use; needs a free Broadcom account ([section 5](#5-vmware-workstation-pro-installation)) |
| Ubuntu 24.04 LTS desktop image (ISO) | [releases.ubuntu.com/24.04](https://releases.ubuntu.com/24.04/) | The main page `ubuntu.com/download/desktop` now offers a newer Ubuntu release first: use the 24.04 page |
| Checksum file for the ISO | [SHA256SUMS](https://releases.ubuntu.com/24.04/SHA256SUMS) | For checking the download ([section 6](#6-ubuntu-2404-lts-iso-preparation-and-verification)) |
| Visual Studio Code | [code.visualstudio.com](https://code.visualstudio.com/) | Downloaded later, inside Ubuntu ([section 11](#11-development-environment-preparation)) |
| Git, Python 3.12, build tools, VMware guest tools | Ubuntu's own package archive | Installed with `apt` inside Ubuntu |

> [!WARNING]
> Download VMware Workstation Pro only from Broadcom, its vendor. Third-party download sites are not an official
> source: an installer from them may be outdated or modified.

## 5. VMware Workstation Pro installation

### 5.1 Download

1. Create a free account on the [Broadcom Support Portal](https://support.broadcom.com). Registration can take time to
   be approved, so register early.
2. Sign in and open the [free downloads for VMware Workstation Pro](https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware%20Workstation%20Pro&freeDownloads=true).
3. Choose the newest release for your host system (Windows or Linux), accept the terms and conditions, and download the
   installer: a `.exe` file for Windows, or a `.bundle` file for Linux.

### 5.2 Install on Windows

1. Open your **Downloads** folder, double-click the VMware installer, and click **Yes** if Windows asks for permission.
2. Click **Next** on the welcome screen.
3. Tick **I accept the terms in the License Agreement** and click **Next**.
4. If a **Compatible Setup** screen appears, tick **Install Windows Hypervisor Platform (WHP) automatically** and click
   **Next**. This screen means Windows' own hypervisor, Hyper-V, is active (it is used by features such as WSL 2,
   Docker Desktop, and Windows security features). Workstation Pro then runs its virtual machines through WHP. They
   work, but can be slower.

   ![The Compatible Setup screen of the VMware Workstation Pro installer, with the Windows Hypervisor Platform option](../media/vmware/installer-compatible-setup.png)

5. Keep the default installation folder, keep **Add VMware Workstation console tools into system PATH** ticked, and
   click **Next**.
6. On **User Experience Settings**, keep the defaults and click **Next**.
7. Keep **Desktop** and **Start Menu Programs Folder** ticked and click **Next**, then click **Install**.
8. When the installation finishes, click **Finish**. Restart your computer if the installer asks you to.

The installer screenshots in this guide come from Workstation Pro 17. Newer releases look very similar.

### 5.3 Install on Linux

Open a terminal in the folder that contains the downloaded `.bundle` file and run it with administrator rights, as
[Broadcom's Linux instructions](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/installing-and-using-workstation-pro/installing-workstation-pro/install-workstation-pro-on-a-linux-host.html)
describe:

```bash
sudo sh VMware-Workstation-*.x86_64.bundle
```

Then start Workstation Pro from your applications menu as your normal user, not as root, and accept the license
agreements on the first start.

**Result:** VMware Workstation Pro opens and shows its home screen.

![The VMware Workstation Pro home screen, with Create a New Virtual Machine highlighted](../media/vmware/workstation-home.png)

## 6. Ubuntu 24.04 LTS ISO preparation and verification

### 6.1 Download the ISO

1. Open [releases.ubuntu.com/24.04](https://releases.ubuntu.com/24.04/) and scroll to the list of files.
2. Download the file whose name contains **`desktop-amd64`** and ends in **`.iso`**, about 6 GB. If there are several,
   choose the highest number. In December 2026 it is `ubuntu-24.04.5.1-desktop-amd64.iso`; every `24.04.x` file is
   Ubuntu 24.04 LTS, and a higher number only includes more updates.
3. Do **not** download files ending in `.torrent`, `.zsync`, `.list`, or `.manifest`, and do not download a
   `live-server` image: it has no desktop.
4. From the same page, also download the small file **`SHA256SUMS`**.

![The Ubuntu 24.04 release page, with a desktop-amd64.iso file highlighted](../media/vmware/ubuntu-24-04-desktop-iso.png)

*The screenshot was taken when 24.04.4 was the newest file; choose the newest one on the page.*

### 6.2 Verify the download

A damaged or modified ISO causes installation failures that are hard to explain. Compare its SHA-256 checksum with
Ubuntu's list. In the commands below, use the exact name of your file.

**On Windows** (PowerShell, in your Downloads folder):

```powershell
Get-FileHash .\ubuntu-24.04.5.1-desktop-amd64.iso -Algorithm SHA256
```

Open `SHA256SUMS` in Notepad and compare the long hexadecimal value on your ISO's line with the *Hash* that
PowerShell prints. They must be identical.

**On Linux** (in the folder that contains both files):

```bash
sha256sum -c SHA256SUMS 2>&1 | grep OK
```

**Expected result:** your file's name followed by `: OK`. Any other result means the download is damaged: download it
again. Ubuntu's tutorial [How to verify your Ubuntu download](https://ubuntu.com/tutorials/how-to-verify-ubuntu) also
shows how to check the signature of `SHA256SUMS` itself.

## 7. Virtual machine creation and configuration

### 7.1 Choose the resources

Give the VM enough to work well, and leave enough for your own system. These are course recommendations:

| Your computer has | Memory for the VM | Processor cores for the VM | VM disk size |
|---|---|---|---|
| 8 GB RAM, 4 cores | 4 GB (4096 MB) | 2 | 50 GB |
| 16 GB RAM, 6–8 cores | 8 GB (8192 MB) | 4 | 80 GB |
| 32 GB RAM or more, 8+ cores | 12–16 GB | 6–8 | 100 GB or more |

- **Never give the VM more than half of your RAM,** and never all of your cores: your own system then becomes too slow
  to use, and the VM with it. Below 4 GB, Ubuntu's desktop and the course tools are slow, and builds can run out of
  memory.
- **Cores:** Windows Task Manager (**Performance → CPU**) shows *Cores* and *Logical processors*; on Linux, `nproc`
  prints the number of logical processors. Leave at least two for your own system.
- **Disk:** the VM's disk is a file that **grows as you use it**, up to the size you set, so 80 GB does not take 80 GB
  at once. Choose a size that still fits on your drive when it is full, plus room for snapshots. Do not keep the wizard's
  suggestion of 20 GB: the course's tools and workspaces need more.

### 7.2 Create the virtual machine

1. On the home screen, click **Create a New Virtual Machine**.
2. Choose **Typical (recommended)** and click **Next**.

   ![The New Virtual Machine Wizard with Typical selected](../media/vmware/new-vm-wizard-typical.png)

3. Choose **I will install the operating system later** and click **Next**. You attach the Ubuntu ISO in step 7, and
   then install Ubuntu yourself with its own installer ([section 8](#8-ubuntu-installation)).
4. Select **Linux** as the guest operating system and **Ubuntu 64-bit** as the version. Click **Next**.
5. Name the virtual machine, for example `ROS2-Jazzy-Ubuntu2404`, and keep the location only if that drive is an SSD with
   enough free space. Click **Next**.
6. Set **Maximum disk size** from the table in 7.1, keep **Split virtual disk into multiple files**, and click **Next**.
7. Click **Customize Hardware…** and set:

   | Device | Setting |
   |---|---|
   | **Memory** | The amount from 7.1 |
   | **Processors** | *Total processor cores* from 7.1 (for example 1 processor × 4 cores, or 2 × 2). Leave *Virtualize Intel VT-x/EPT or AMD-V/RVI* unticked: the course does not need a VM inside the VM. |
   | **New CD/DVD (SATA)** | **Use ISO image file** → **Browse…** → your Ubuntu 24.04 ISO; keep **Connect at power on** ticked |
   | **Network Adapter** | **NAT**: the VM uses your computer's internet connection, with no extra setup |
   | **Display** | Keep **Accelerate 3D graphics** ticked and the graphics memory at its recommended default |
   | USB Controller, Sound Card | Keep the defaults |

   ![The Memory page of the Hardware settings](../media/vmware/hardware-memory.png)

   ![The Processors page of the Hardware settings, with the virtualization engine options unticked](../media/vmware/hardware-processors.png)

   ![The Display page of the Hardware settings, with Accelerate 3D graphics ticked](../media/vmware/hardware-display.png)

   *The screenshots show 4 GB and 4 cores; choose your values from the table in 7.1.*

8. Click **Close**, then **Finish**.

### 7.3 What these settings do

- **NAT** places the VM behind a virtual router on your computer (VMware's default *VMnet8* network). The VM reaches
  the internet through your connection, on Wi-Fi, Ethernet, or VPN. Bridged mode, where the VM appears on your local
  network as a separate device, is not needed for now and often fails on university or public networks.
- **Accelerate 3D graphics** lets graphical programs use VMware's virtual 3D driver (OpenGL 4.3 for Linux guests),
  which helps RViz and Gazebo later in the course. It does not give the VM your real graphics card. Ubuntu 24.04 has a
  known display problem with 3D acceleration in some versions; [section 13](#13-common-problems-and-troubleshooting)
  explains what to do if you see it.
- **Memory and cores** can be changed later in **VM → Settings** while the VM is powered off.
- **Snapshots** save the VM's state so that you can return to it. You take your first one in
  [section 11.7](#117-take-a-snapshot), when the setup is complete.

## 8. Ubuntu installation

1. Select the VM and click **Power on this virtual machine**. At the boot menu, choose **Try or Install Ubuntu** (or
   wait a few seconds).
2. Work through the installer. The screens can differ slightly between 24.04 releases; when a screen is not listed
   here, keep the default and click **Next**.

   | Screen | Choose |
   |---|---|
   | Language | Your language, for example English |
   | Accessibility | Nothing needed: **Next** |
   | Keyboard layout | Your keyboard, for example **English (US)**; add Arabic later in Settings if you need it |
   | Internet connection | **Use wired connection**: the VM's NAT network appears as a wired connection |
   | What do you want to do with Ubuntu? | **Install Ubuntu** |
   | How would you like to install Ubuntu? | **Interactive installation** |
   | What apps would you like to install? | **Default selection** |
   | Install recommended proprietary software? | Optional in a VM; you can leave both boxes unticked |
   | How do you want to install Ubuntu? | **Erase disk and install Ubuntu** |
   | Create your account | Your name; computer name, for example `ros2-dev-vm`; a username in lowercase letters, without spaces; a password you will remember; keep **Require my password to log in** |
   | Select your timezone | Your city, for example **Amman** |
   | Review your choices | **Install** |

   > [!NOTE]
   > **Erase disk and install Ubuntu is safe here.** It erases only the VM's virtual disk, a file on your computer,
   > not your real disk or your files.

3. Wait while Ubuntu installs, about 10–20 minutes. Do not close the VM window or let your computer sleep.
4. Click **Restart now**. When the screen says *Please remove the installation medium, then press ENTER*, press
   **Enter**.
5. Log in with your password. Skip or close the welcome screens.
6. Disconnect the ISO so that the VM never starts the installer again: **VM → Settings → CD/DVD (SATA)**, untick
   **Connected** and **Connect at power on**, and click **OK**.

**Write down your username and password** somewhere safe. You type the password often, for example for `sudo`.

> [!TIP]
> **Mouse or keyboard stuck inside the VM?** Press **Ctrl + Alt** to release them to your own system. Click inside the VM
> window, or press **Ctrl + G**, to give them back to the VM.

## 9. Initial Ubuntu configuration and system updates

Open a terminal: press **Ctrl + Alt + T**, or open **Show Apps** and search for *Terminal*. Then update Ubuntu:

```bash
sudo apt update
sudo apt upgrade -y
sudo apt autoremove -y
sudo reboot
```

| Command | What it does |
|---|---|
| `sudo apt update` | Downloads the list of the newest packages; `sudo` runs the command as administrator |
| `sudo apt upgrade -y` | Installs all available updates; `-y` answers *yes* to the question |
| `sudo apt autoremove -y` | Removes packages that are no longer needed |
| `sudo reboot` | Restarts Ubuntu, so that updates such as a new kernel take effect |

When `sudo` asks for your password, **nothing appears while you type it**. This is normal: type it and press **Enter**.
The first upgrade can take 5–15 minutes, with hundreds of packages, because the ISO is months old.

**Check** that you have the right system:

```bash
lsb_release -d
uname -m
```

**Expected result:** `Description: Ubuntu 24.04.x LTS` (with your point release in place of `x`) and `x86_64`.

**Recommended settings** (open **Settings**):

- **Power:** set *Screen Blank* to *Never* and turn *Automatic Suspend* off, so that long installations and builds are
  not interrupted.
- **Displays:** choose a comfortable resolution and scale; on a high-resolution screen, try 200%.

## 10. VMware guest tools and desktop integration

Guest tools let the VM work with your computer: the screen resizes with the window, copy and paste works between your
system and Ubuntu, and the clock stays in sync. For Linux guests, VMware recommends **open-vm-tools**, the version that
Ubuntu itself provides. Do not use the menu **VM → Install VMware Tools** for Ubuntu: VMware's own Linux tools package
is no longer developed.

open-vm-tools may already be installed. This command installs the desktop version, or confirms that it is there:

```bash
sudo apt install open-vm-tools-desktop -y
sudo reboot
```

**Check:**

```bash
systemctl is-active open-vm-tools
```

**Expected result:** `active`. Resize the VM window: Ubuntu's desktop follows the new size. Copy text in your own
system and paste it in Ubuntu's terminal with **Ctrl + Shift + V**.

| Feature | Where to set it |
|---|---|
| Screen follows the window size | **View → Autosize → Autofit Guest** |
| Full screen | **View → Full Screen** (or **Ctrl + Alt + Enter**) |
| Copy and paste, drag and drop | On by default: **VM → Settings → Options → Guest Isolation** |
| Shared folders with your computer | Optional: **VM → Settings → Options → Shared Folders** |

## 11. Development environment preparation

Install the tools of Lecture 02 and the course. Every command here works on Ubuntu 24.04.

### 11.1 Build tools

```bash
sudo apt install build-essential cmake -y
gcc --version
cmake --version
```

`build-essential` installs the C and C++ compilers (`gcc`, `g++`) and `make`; `cmake` describes how C++ projects, and
ROS 2 packages, are built. **Expected result:** gcc 13.x and cmake 3.28.x.

### 11.2 Command-line utilities

```bash
sudo apt install git curl wget tree -y
```

`curl` and `wget` download files; `tree` draws folder structures (Lecture 02 and the
[Week 01 task](../../tasks/weekly-task.md) use it).

### 11.3 Python 3.12 and virtual environments

Ubuntu 24.04 includes Python 3.12. Add pip, virtual environments, and the Python development headers:

```bash
python3 --version
sudo apt install python3-pip python3-venv python3-dev -y
```

**Expected result:** `Python 3.12.x`.

Ubuntu 24.04 protects its own Python: `pip install` outside a virtual environment stops with the error
`externally-managed-environment`. Install Python packages from Ubuntu with `apt` (named `python3-…`), or inside a
virtual environment:

```bash
python3 -m venv ~/course-venv
source ~/course-venv/bin/activate
python --version
pip --version
deactivate
```

While the environment is active, the prompt starts with `(course-venv)` and `pip install` installs packages only into
it. `deactivate` returns to the system Python.

### 11.4 Git

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --global --list
```

Use the name and email address of your GitHub account. The [Git and GitHub guide](git-basics.md) explains the rest.

### 11.5 VS Code

Install VS Code as the lecture's [VS Code Installation](../lecture-content.md#vs-code-installation) section shows: in
Firefox inside Ubuntu, download the **.deb** package from [code.visualstudio.com](https://code.visualstudio.com/), then:

```bash
cd ~/Downloads
sudo apt install ./code_*.deb
code --version
```

If the installation asks whether to add Microsoft's package repository, answer **Yes**: VS Code then updates with the
rest of Ubuntu. Install the extensions of the lecture's
[Essential VS Code Extensions for ROS 2](../lecture-content.md#essential-vs-code-extensions-for-ros-2) section, but
not the deprecated Microsoft **ROS** extension (`ms-iot.vscode-ros`): its publisher recommends the
**Robotics Developer Environment** extension pack by Ranch Hand Robotics instead.

### 11.6 ROS 2: now and later

ROS 2 Jazzy Jalisco is installed later in the course; follow your instructor's guidance on when. Your VM is ready for
it once this guide is complete. Now, check only that Ubuntu uses a UTF-8 locale, which the ROS 2 installation needs:

```bash
locale
```

**Expected result:** lines such as `LANG=en_US.UTF-8`; every value ends in `UTF-8`. When you install ROS 2, follow the
[official installation page](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html), as the lecture's
[ROS 2 Jazzy Jalisco Installation](../lecture-content.md#ros-2-jazzy-jalisco-installation) section says.

### 11.7 Take a snapshot

Save this clean, working state:

1. Shut Ubuntu down: the power menu at the top right → **Power Off**, or `sudo shutdown -h now`.
2. In Workstation Pro, select the VM and choose **VM → Snapshot → Take Snapshot**.
3. Name it `Clean Ubuntu 24.04 + dev tools`, add today's date in the description, and click **Take Snapshot**.

**To return to a snapshot:** power the VM off, open **VM → Snapshot → Snapshot Manager**, select the snapshot, and
click **Go To**. Everything changed after the snapshot is lost, so first copy any work you want to keep, for example by
pushing it to GitHub.

**Snapshot habits:**

- Take a snapshot before each big change: installing ROS 2, a large package, or an experiment.
- Keep only a few snapshots and delete old ones in the Snapshot Manager: each one uses disk space.
- A snapshot is not a backup: it lives in the same folder as the VM. Keep your work on GitHub.

## 12. Environment validation checklist

Run each check in the terminal. When every result matches, your environment is ready.

| Check | Command or action | Expected result |
|---|---|---|
| Ubuntu version | `lsb_release -d` | `Ubuntu 24.04.x LTS` |
| Architecture | `uname -m` | `x86_64` |
| Memory | `free -h` | *total* close to the memory you gave the VM |
| Processor cores | `nproc` | The number of cores you gave the VM |
| Disk space | `df -h /` | *Size* close to your VM's disk size, with at least 20 GB available |
| Internet | `ping -c 3 ubuntu.com` | `3 received`, `0% packet loss` |
| Updates | `sudo apt update` | Ends with `All packages are up to date.` |
| Guest tools | `systemctl is-active open-vm-tools` | `active`; the screen follows the window size; copy and paste work |
| Build tools | `gcc --version` and `cmake --version` | gcc 13.x and cmake 3.28.x |
| Python | `python3 --version` | `Python 3.12.x` |
| Virtual environments | `python3 -m venv --help` | Usage text, not an error |
| Git | `git --version` and `git config --global --list` | A version number, and your name and email |
| VS Code | `code --version` | A version number, a commit ID, and `x64` |
| tree | `tree --version` | A version number |
| Locale | `locale` | Values ending in `UTF-8` |
| Snapshot | **VM → Snapshot → Snapshot Manager** | Your `Clean Ubuntu 24.04 + dev tools` snapshot |

## 13. Common problems and troubleshooting

When something breaks: read the error message, find it below, and try the fix. If you are still stuck after about an
hour, ask your instructor, or return to your last snapshot.

### Installation and starting the VM

| Problem | Cause | Fix |
|---|---|---|
| VMware says Intel VT-x or AMD-V is disabled or not available | Hardware virtualization is off in the BIOS/UEFI | Restart the computer, open its BIOS/UEFI setup (usually **F2**, **F10**, **F12**, or **Del** while it starts), turn on *Intel Virtualization Technology (VT-x)* or *SVM Mode (AMD-V)*, save, and restart |
| The VM does not start on Windows, with a message about Hyper-V, Device Guard, or Credential Guard | Windows' hypervisor is on, and the Windows Hypervisor Platform is missing | Turn on **Windows Hypervisor Platform** in **Windows Features** (search *Turn Windows features on or off*) and restart, or reinstall Workstation Pro and tick the WHP option ([section 5.2](#52-install-on-windows)) |
| The installer refuses the processor or the VM will not run on an old computer | Workstation Pro 26H2 needs a processor launched in 2017 or later | Ask your instructor ([section 2](#2-supported-host-operating-systems-and-processor-architectures)) |
| Boot shows *Operating System not found* | No ISO connected, or the ISO is damaged | **VM → Settings → CD/DVD (SATA)**: select the ISO and tick **Connected**; verify the ISO ([section 6.2](#62-verify-the-download)) |
| The Ubuntu installer starts again after installation | The ISO is still connected | Disconnect it ([section 8](#8-ubuntu-installation), step 6) and restart the VM |
| Password rejected after installation | Caps Lock, or a different keyboard layout than during installation | Check Caps Lock and the keyboard layout shown at the top of the login screen |

### Performance and display

| Problem | Cause | Fix |
|---|---|---|
| The VM, or your whole computer, is very slow | Too few or too many resources for the VM, another heavy program, or the VM on a hard disk | Use the values of [section 7.1](#71-choose-the-resources); close other programs; keep the VM on an SSD. On Windows, Workstation Pro is slower when Hyper-V is on; turning Hyper-V off affects WSL 2, Docker Desktop, and Windows security features, so ask your instructor first |
| Some windows or the desktop wallpaper are blank or display wrongly | A known Ubuntu 24.04 problem with GTK 4 apps under VMware 3D acceleration ([bug 2061118](https://bugs.launchpad.net/ubuntu/+source/gtk4/+bug/2061118)) | Install all updates (`sudo apt update && sudo apt upgrade`). If it remains, power off the VM, untick **Accelerate 3D graphics** in **VM → Settings → Display**, and start it again; 3D programs then run more slowly |
| Black screen, or RViz or Gazebo crashes or draws nothing | 3D driver problem | Update Ubuntu and Workstation Pro; try the VM with **Accelerate 3D graphics** off; for one program, start it with `LIBGL_ALWAYS_SOFTWARE=1` in front of the command, which uses slower software drawing |
| The screen does not follow the window size; copy and paste do not work | Guest tools missing | Install `open-vm-tools-desktop` and restart ([section 10](#10-vmware-guest-tools-and-desktop-integration)) |
| Drag and drop between your system and Ubuntu does not work | Ubuntu's default Wayland session limits it | Use copy and paste, or shared folders; or log out, click the gear icon on the login screen, choose **Ubuntu on Xorg**, and log in |

### Network and packages

| Problem | Cause | Fix |
|---|---|---|
| No internet in the VM | Network adapter not connected, or not NAT | **VM → Settings → Network Adapter**: tick **Connected** and **Connect at power on**, choose **NAT**; check your own internet |
| Still no internet with NAT | VMware's virtual network is damaged | Close all VMs, open **Edit → Virtual Network Editor** as administrator, click **Restore Defaults**, and restart the VM |
| `Unable to locate package` | The package list is old | Run `sudo apt update`, then repeat the command |
| `Could not get lock /var/lib/dpkg/lock-frontend` | Automatic updates are running | Wait a few minutes and try again; do not delete the lock files |
| `dpkg was interrupted` | An earlier installation stopped in the middle | `sudo dpkg --configure -a`, then `sudo apt --fix-broken install` |
| `error: externally-managed-environment` from `pip` | Ubuntu 24.04 protects its system Python | Use a virtual environment ([section 11.3](#113-python-312-and-virtual-environments)) or the `python3-…` package from `apt` |

### Disk, memory, and snapshots

| Problem | Cause | Fix |
|---|---|---|
| `No space left on device` | The VM disk is full | Free space: `sudo apt autoremove` and `sudo apt clean`, and delete files you do not need. Making the disk bigger needs **VM → Settings → Hard Disk → Expand** (only when the VM has no snapshots) and then resizing the partition inside Ubuntu: ask your instructor |
| Your own drive fills up | The VM disk grew, and snapshots keep old data | Delete old snapshots in the Snapshot Manager |
| A build, later in the course, stops with an out-of-memory error | Too many parallel compile jobs for the VM's memory | Give the VM more memory, or limit parallel jobs, for example `colcon build --parallel-workers 2` |
| Something is broken and you cannot fix it | — | Return to your last snapshot ([section 11.7](#117-take-a-snapshot)) |

## 14. Video walkthrough

[**VMware and Ubuntu Installation — Video Walkthrough**](https://drive.google.com/drive/folders/1MpY06MgIxxAhx13vbqUw_ZD43AExQ-NG?usp=drive_link)
(Google Drive), recorded by Khaled Al Ahmad, the lecturer of Lecture 02.

The video shows, on Windows: installing VMware Workstation Pro, creating the virtual machine, installing Ubuntu, and
installing VS Code and Python tools. It is useful to see the screens, but it was recorded with older versions. The
differences below come from the written notes and screenshots published with the recording; this guide is the
reference wherever they differ.

| Topic | In the video | In this guide |
|---|---|---|
| Where VMware comes from | A third-party download site | Broadcom, the vendor ([section 5.1](#51-download)) |
| VMware version | Workstation Pro 17 | The newest release; the screens are very similar |
| Compatible Setup screen | **Next** without the WHP option | Tick **Install Windows Hypervisor Platform (WHP) automatically** ([section 5.2](#52-install-on-windows)) |
| Ubuntu version | Ubuntu 22.04 | Ubuntu 24.04 LTS ([section 6](#6-ubuntu-2404-lts-iso-preparation-and-verification)) |
| Creating the VM | ISO selected in the wizard, with VMware's automatic *Easy Install* | *I will install the operating system later*, then the ISO in the CD/DVD settings ([section 7.2](#72-create-the-virtual-machine)) |
| Disk, memory, and cores | 30 GB, 4 GB, 4 cores | Chosen from your computer ([section 7.1](#71-choose-the-resources)) |
| Ubuntu installer | The Ubuntu 22.04 installer | The Ubuntu 24.04 installer ([section 8](#8-ubuntu-installation)) |
| VS Code | `sudo snap install code --classic` | The `.deb` package, as in the lecture ([section 11.5](#115-vs-code)); both are official |
| Python | Python 3.10 | Python 3.12, with virtual environments ([section 11.3](#113-python-312-and-virtual-environments)) |

## 15. Official documentation and additional resources

**VMware Workstation Pro** (Broadcom)

- [Workstation Pro 26H2 release notes](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/release-notes/vmware-workstation-pro-26h2-release-notes.html)
- [Processor requirements for host systems](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/introduction-and-system-requirements/host-system-requirements-for-workstation-pro/processor-requirements-for-host-systems.html)
  and [Supported host operating systems](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/introduction-and-system-requirements/host-system-requirements-for-workstation-pro/supported-host-operating-systems.html)
- [Installing Workstation Pro](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/installing-and-using-workstation-pro/installing-workstation-pro.html)
- [Running Workstation Pro on a Hyper-V enabled host](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/running-workstation-on-a-hyper-v-enabled-host.html)
- [Take a snapshot of a virtual machine](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/using-virtual-machines-in-workstation-pro-user-guide/taking-snapshots-of-virtual-machines/take-a-snapshot-of-a-virtual-machine.html)
- [Configuring network address translation](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/configuring-network-connections/configuring-network-address-translation-1.html)
- [Virtual machine graphics support](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/using-vmware-workstation-pro/introduction-and-system-requirements/virtual-machine-requirements/virtual-machine-graphics-and-keyboard-support.html)
- [open-vm-tools](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/13-1-0/vmware-tools-administration/introduction-to-vmware-tools/open-vm-tools.html)
  and [Install open-vm-tools](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/13-1-0/vmware-tools-administration/installing-vmware-tools/install-open-vm-tools.html)
- [VMware Workstation Pro and Fusion product page](https://www.vmware.com/products/desktop-hypervisor/workstation-and-fusion)

**Ubuntu**

- [Ubuntu 24.04 LTS releases](https://releases.ubuntu.com/24.04/) and [How to verify your Ubuntu download](https://ubuntu.com/tutorials/how-to-verify-ubuntu)
- [Ubuntu 24.04 release notes](https://documentation.ubuntu.com/release-notes/24.04/)
- [The Linux command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners)

**Development tools and ROS 2**

- [Visual Studio Code on Linux](https://code.visualstudio.com/docs/setup/linux)
- [Python 3.12: venv](https://docs.python.org/3.12/library/venv.html)
- [Git documentation](https://git-scm.com/doc)
- [ROS 2 Jazzy documentation](https://docs.ros.org/en/jazzy/) and [ROS 2 Jazzy on Ubuntu (deb packages)](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html)

**Community**

- [ROS Discourse](https://discourse.ros.org/)

---

<sub>Written for this course from the virtual machine guide of the workshop *Linux Basics for ROS 2 Development* by the Cyber
Robot Team (Apache License 2.0; see the [resources](../resources.md#credits-and-license)) and from the VMware material
and screenshots of Khaled Al Ahmad's video walkthrough. Changed for this course: rewritten for VMware Workstation Pro,
shortened, and updated for the current versions of VMware, Ubuntu 24.04, and the development tools.</sub>

[Course index](../../../../README.md#curriculum) · [Lecture content](../lecture-content.md) · [Practical examples](../practical-examples.md) · [Resources](../resources.md) · [Week 01 task](../../tasks/weekly-task.md)
