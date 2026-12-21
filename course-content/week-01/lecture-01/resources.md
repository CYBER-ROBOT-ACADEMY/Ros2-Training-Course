# Lecture 01 — Robot fundamentals: resources

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · [Practical examples](practical-examples.md) · **Resources** · [Week 01 task](../tasks/weekly-task.md)

## Official documentation

| Resource | Version or date | Used for |
|---|---|---|
| [FAIRINO FR5 manufacturer specification](https://fairino.com/FR/4.html), "ROBOT ARM" table | Accessed 2026-10-11 (source date); the page has no revision identifier | The FR5 reference card below |
| [FAIRINO manual, robot introduction](https://fairino-doc-en.readthedocs.io/3.9.8/CobotsManual/robot_brief_introduction.html) | Version 3.9.8 | Optional motion-range and coordinate-system illustrations; no DH mathematics is required today |
| MoveIt 2 and ROS 2 documentation for the demonstration package | ROS 2 Humble (the demonstrations) | Instructor demonstrations A, B, and C |

## Figures used in the opening

Checked on 2026-12-13; the robot and AI figures updated to 2026 on 2026-12-18. The calculated values are ours, not the
sources'.

| Statement | Figure | Source |
|---|---|---|
| A computer beat the world chess champion | 1997: IBM's Deep Blue beat Garry Kasparov | [IBM, Deep Blue](https://www.ibm.com/history/deep-blue) |
| Robots working in factories | 5 million industrial robots at the end of 2025, the latest count; 655,000 new ones forecast for 2026, up 9% | [International Federation of Robotics, 2026-09-24](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally) (read 2026-12-18) |
| More than one new robot every minute | Calculated: 655,000 ÷ 525,600 minutes in a year = 1.25 per minute, about 150 in two hours | From the row above; industrial robots only |
| Robots outside factories, sold in 2025 | Transport and logistics 117,488; hospitality 55,941; professional cleaning 44,644; agriculture 17,141; inspection and maintenance 6,467; medical 15,300, of which surgical 8,400; consumer almost 34.2 million. From a sample of 238 suppliers, so the real numbers may be higher | International Federation of Robotics, September 2026: [press release](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent), [graph](https://ifr.org/downloads/press_docs/Graph_Service_Robots_share_2025_1600x900.jpg), and [presentation](https://ifr.org/downloads/press_docs/Market_Presentation_WR_Press_Conference_2026.pdf), page 28 (read 2026-12-18) |
| Warehouse robots in use at Amazon | More than 1 million, announced 2025-06-30; no newer count found | [Amazon](https://www.aboutamazon.com/news/operations/amazon-million-robots-ai-foundation-model) (read 2026-12-18) |
| Surgical robots in use, da Vinci only | 12,094 systems on 2026-09-30, up 12% | [Intuitive, third-quarter 2026 results](https://isrg.intuitive.com/news-releases/news-release-details/intuitive-announces-third-quarter-earnings-6) |
| Rovers on Mars | 2 active NASA rovers | NASA: [Curiosity](https://science.nasa.gov/mission/msl-curiosity/) and [Perseverance](https://science.nasa.gov/mission/mars-2020-perseverance/), both "Active Mission" (read 2026-12-18) |
| Robots in use, marked * in [`where-robots-work.png`](media/where-robots-work.png) | **Our estimates**, not official counts: homes 34 million+, hotels and restaurants 55,000+, cleaning 44,000+, farms 17,000+, inspection and dangerous places 6,400+. Each is the number sold in 2025, rounded down; it assumes that those robots still work, and leaves out all older ones | From the sales row above; "dangerous places" uses the inspection and maintenance group |
| More than 40 million robots in total | **Our estimate**, not an official number: 5 million (factories, in use) + 34.2 million (consumer robots sold in 2025) + 1 million (Amazon) = 40.2 million. It assumes that the home robots sold in 2025 still work, and leaves out all older home robots, so it is a minimum | From the rows above; no official total was found |
| AI spending in 2026 | Forecast: $2.67 trillion, up 49.5% from 2025. Spending on AI products, services, and infrastructure | [Gartner, 2026-09-16](https://www.gartner.com/en/newsroom/press-releases/2026-09-16-gartner-forecasts-worldwide-ai-spending-to-grow-49-point-5-percent-in-2026) |
| About 1.9 trillion JOD, more than five billion dinars a day | Calculated: 2,670 × 0.709 = 1,893 billion JOD; ÷ 365 = 5.19 billion JOD a day | Rate: 1 USD = 0.709 JOD, the 2025 average ([CEIC](https://www.ceicdata.com/en/indicator/jordan/exchange-rate-against-usd)) |

## Where robots work, and ROS 2

| Statement | Source or validation note |
|---|---|
| ROS is a set of software libraries and tools for building robot applications, and it is open source | [ros.org](https://www.ros.org/) (read 2026-12-18) |
| Robots are used in factories, in services, and in medicine | [International Federation of Robotics, industrial robots](https://ifr.org/industrial-robots) and [service robots](https://ifr.org/service-robots) (read 2026-12-18) |

## Definition of a robot

The definition in [lecture content, section 5.2](lecture-content.md#52-what-is-a-robot), is written for this course. Its purpose part follows the robot
entry of [ISO
8373:2021](https://standards.iteh.ai/catalog/standards/iso/45d6d293-56e4-47ad-b09f-b86c54d86371/iso-8373-2021), "to
perform locomotion, manipulation or positioning".

## FR5 reference card

Source: [FAIRINO FR5 manufacturer specification](https://fairino.com/FR/4.html), "ROBOT ARM" specification table,
checked on 2026-10-11. The live page has no visible specification revision identifier; keep this access date.

| Property | Published value |
|---|---|
| Manufacturer / model | FAIRINO / FR5 |
| Arm DOF | 6 rotary joints |
| Reach | 922 mm |

Joint numbering follows the base-to-tool order of the manufacturer's named axes.

| Joint | Axis name | Lower bound (degrees) | Upper bound (degrees) |
|---|---|---|---|
| J1 | Base | −175 | +175 |
| J2 | Shoulder | −265 | +85 |
| J3 | Elbow | −160 | +160 |
| J4 | Wrist 1 | −265 | +85 |
| J5 | Wrist 2 | −175 | +175 |
| J6 | Wrist 3 | −175 | +175 |

The source lists an optional ±360° range for Wrist 3; this card uses the default ±175° range. Do not mix the FR5,
FR5-C, and FR5-WML specifications. These are published specifications for a documentation exercise, not confirmed
limits for a particular installed robot, whose configuration may impose narrower limits. No motion commands are part of
this lecture. For an offline answer, cite this card, its source URL, and its verification date; do not claim that you
accessed the live page if you only used this card.

## Credits

This lecture is adapted from the L01 workshop prepared by Majd Hammad.

---

[Course index](../../../README.md#curriculum) · [Lecture content](lecture-content.md) · [Practical examples](practical-examples.md) · **Resources** · [Week 01 task](../tasks/weekly-task.md)
