# 26929: Simulation of a sliding block on a rotating disc

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26929](https://github.com/sympy/sympy/issues/26929) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-07 |
| **Updated** | 2024-08-09 |

## Body

Hi, I'm trying to model a system where a block slides on a rotating disc using the `CoulombKineticFriction` actuator I implemented recently (#26412). There are some points that are unclear to me, so I would like to discuss them together, so I opened this issue.

<img width="589" alt="Screenshot 2024-08-07 at 18 41 46" src="https://github.com/user-attachments/assets/cefe93aa-1847-4380-9fff-d90aae07faa1">

I made this schematic diagram using Microsoft Powerpoint. Since I couldn't find a good resource/paper to refer to, this system's kinematics relies on my physical understanding. The forces acting on this system are:
- gravitational force
- normal force
- friction force
- centrifugal force ($F_{cf}$)
- centripetal force ($F_{cp}$)

I assume the block is initially sliding, moving in the direction opposite to the disc's rotation due to the relative motion, and the kinetic friction acts in the direction opposite to this relative motion. In other words, the rotation of the disc and the direction of the friction force are counterclockwise, while the block moves clockwise (linear motion).

Here is what I'm confused about: the simulation and equations of motion will vary depending on the motion of the block—whether it flies off the disc at some point or continues to slide on the disc without flying off.
- If the block flies off the disc, it means the centrifugal force exceeds the frictional force and normal force that keep the block on the surface.
- If the block slides on the disc but doesn't fly off, it means that the centrifugal force is significant but not enough to overcome the friction and normal force, keeping the block on the disc, and the block is moving due to kinetic friction.

I'm not sure which scenario would better suit the simulation and if this system is valid.

@moorepants @tjstienstra 
