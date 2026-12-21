# Ubuntu 24.04 Dual Boot Guide (Windows + Ubuntu)

[Course index](../../../../README.md#curriculum) · [Lecture content](../lecture-content.md) · [Practical examples](../practical-examples.md) · [Resources](../resources.md) · [Week 01 task](../../tasks/weekly-task.md)

> [!WARNING]
> **Safety notes for this course (added to the original guide)**
>
> - **Back up your files before you start.** Shrinking a partition and installing a second operating system change
>   your disk; a mistake can delete your data. Copy your important files to an external drive or cloud storage first.
> - **BitLocker or Device Encryption:** if Windows encrypts your drive, changing Secure Boot or the partitions can
>   make Windows ask for the BitLocker recovery key when it next starts. Make sure you have the recovery key before
>   you begin.
> - Work only in the unallocated space you create in section 4. Never delete or format the existing Windows
>   partitions or the small EFI system partition that Windows Boot Manager uses.
> - If you are unsure at any step, stop and ask your instructor, or use a virtual machine instead:
>   [VMware Workstation Pro setup guide](vm.md).

## 1. Device Specifications (Recommended Minimum)

| Component | Practical Minimum |
|-----------|-------------------|
| CPU | Intel i5 6th Gen or older Ryzen 5 |
| RAM | 8 GB |
| Storage | SSD |
| Free Space (on SSD) | 60–80 GB |
| GPU | Intel HD / UHD |

ROS2 + RViz will run properly. Gazebo works for light simulations only.

## 2. Requirements

- 8 GB USB flash drive
- Rufus: **https://rufus.ie**
- Ubuntu 24.04 ISO: **https://releases.ubuntu.com/24.04/**

## 3. Create Bootable USB

1. Download Ubuntu ISO. from link https://ubuntu.com/download/desktop

![Download Ubuntu ISO](../media/dual-boot/download-ubuntu-iso.png)

> [!NOTE]
> **Course note:** https://ubuntu.com/download/desktop now offers a newer Ubuntu release first. This course uses Ubuntu
> 24.04 LTS: download the file whose name contains `desktop-amd64` and ends in `.iso` from
> [releases.ubuntu.com/24.04](https://releases.ubuntu.com/24.04/), and check it as the
> [VMware guide, section 6](vm.md#6-ubuntu-2404-lts-iso-preparation-and-verification) shows.

2. Install and open Rufus. from link https://rufus.ie

![Install Rufus](../media/dual-boot/install-rufus.png)

3. Insert USB flash drive.

![Install Rufus1](../media/dual-boot/install-rufus-1.png)

4. Select Ubuntu ISO.

![Install Rufus2](../media/dual-boot/install-rufus-2.png)

![Install Rufus3](../media/dual-boot/install-rufus-3.png)

5. Click Start.

![Install Rufus4](../media/dual-boot/install-rufus-4.png)

![Install Rufus5](../media/dual-boot/install-rufus-5.png)

**Note:** After this step, the USB cannot be used for storage until formatted again.

## 4. Create Free Space in Windows

1. Right-click Windows icon

![Create Free Space in Windows](../media/dual-boot/create-free-space-in-windows.png)

2. Select Disk Management
3. Right-click on C: (SSD)
4. Select Shrink Volume

![Create Free Space in Windows1](../media/dual-boot/create-free-space-in-windows-1.png)

5. Enter size in MB

**Recommended:** 100000 MB (~100 GB)

![Create Free Space in Windows2](../media/dual-boot/create-free-space-in-windows-2.png)

You should see Unallocated Space after shrinking.

![Create Free Space in Windows3](../media/dual-boot/create-free-space-in-windows-3.png)

## 5. Disable Secure Boot

> [!NOTE]
> **Course note:** Ubuntu 24.04 can also be installed with Secure Boot on; this guide turns it off, as the original
> workshop did. If your drive uses BitLocker, read the safety notes at the top of this guide first.

**Check Status**
1. Search for System Information
2. Confirm Secure Boot State = Off

![Create Free Space in Windows4](../media/dual-boot/create-free-space-in-windows-4.png)

![Create Free Space in Windows5](../media/dual-boot/create-free-space-in-windows-5.png)

**If Secure Boot is On**

Restart the device and follow:
1. Troubleshoot → Advanced Options → UEFI Firmware Settings

![Create Free Space in Windows6](../media/dual-boot/create-free-space-in-windows-6.gif)

Then:
1. Boot Menu → Secure Boot → Disable
2. Exit → Save Changes & Reset

![Create Free Space in Windows7](../media/dual-boot/create-free-space-in-windows-7.png)

![Create Free Space in Windows8](../media/dual-boot/create-free-space-in-windows-8.png)

![Create Free Space in Windows9](../media/dual-boot/create-free-space-in-windows-9.png)

Return to Windows and confirm Secure Boot is Off.

## 6. Enter Boot Menu (Common Devices)

| Brand | Boot Key |
|-------|----------|
| Lenovo | F12 |
| HP | F9 |
| Dell | F12 |
| ASUS | F8 |
| Acer | F12 |
| MSI | F11 |
| Toshiba | F12 |

Restart and repeatedly press the corresponding key.

## 7. Install Ubuntu

1. Select USB from Boot Menu.
2. Choose Install Ubuntu.

![Enter Boot Menu](../media/dual-boot/enter-boot-menu.png)

![Install Ubuntu](../media/dual-boot/install-ubuntu.png)

![Install Ubuntu2](../media/dual-boot/install-ubuntu-2.png)

![Install Ubuntu3](../media/dual-boot/install-ubuntu-3.png)

![Install Ubuntu4](../media/dual-boot/install-ubuntu-4.png)

![Install Ubuntu5](../media/dual-boot/install-ubuntu-5.png)

![Install Ubuntu6](../media/dual-boot/install-ubuntu-6.png)

![Install Ubuntu7](../media/dual-boot/install-ubuntu-7.png)

3. Select Something Else (Manual Partitioning).
4. Use only the Unallocated Space.

> [!NOTE]
> **Course note:** in the Ubuntu 24.04 installer this option is named **Manual installation**, as the screenshots
> show.

## 8. Required Partitions

You need three partitions:

| Mount Point | Type | File System | Size |
|-------------|------|-------------|------|
| swap | Logical | swap | RAM × 2 (Max 8GB) |
| / (root) | Primary | ext4 | 60–70% of free space |
| /home | Logical | ext4 | Remaining space |

![Install Ubuntu8](../media/dual-boot/install-ubuntu-8.png)

![Install Ubuntu9](../media/dual-boot/install-ubuntu-9.png)

![Install Ubuntu10](../media/dual-boot/install-ubuntu-10.png)

**Example (100GB Free Space)**

| Partition | Size |
|-----------|------|
| swap (RAM = 8GB) | 8GB |
| / | 60–70GB |
| /home | 22–32GB |

Bootloader installation device: main disk (usually /dev/sda).

> [!NOTE]
> **Course note:** on laptops with an NVMe SSD, the main disk is usually named `/dev/nvme0n1` instead of
> `/dev/sda`. On computers that start with UEFI and use a GPT disk, partitions are not marked Primary or Logical:
> create the same mount points and sizes, and leave the existing EFI system partition unformatted.

**Do not modify existing Windows partitions.**

![Install Ubuntu11](../media/dual-boot/install-ubuntu-11.png)

## 9. After Installation

After reboot and removing flash drive, GRUB menu will appear:
- Ubuntu
- Windows Boot Manager

You can choose the desired OS at each startup.

---

[Course index](../../../../README.md#curriculum) · [Lecture content](../lecture-content.md) · [Practical examples](../practical-examples.md) · [Resources](../resources.md) · [Week 01 task](../../tasks/weekly-task.md)
