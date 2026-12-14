# 27080: continuum_mechanics beam upgrade to support 2D structures

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27080](https://github.com/sympy/sympy/issues/27080) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2024-09-18 |
| **Updated** | 2024-10-08 |

## Body

## `continuum_mechanics`  `Beam` Upgrade to Support 2D Structures

Hello,  
I’m a civil engineering student and I'm planning to upgrade the beam module in the coming weeks as part of my graduation project. I want to contribute to SymPy by adding new functionality to  `continuum_mechanics` .

### Project Overview

The objective of this project is to expand the `continuum_mechanics` module to handle two-dimensional structures using singularity functions. This expansion will enable users to perform symbolic analyses on any 2D structures.

To clarify what I mean with 1D and 2D 
![image](https://github.com/user-attachments/assets/44825800-9e2a-4875-8a1d-4d32d6107546)


### Outline of proposed changes
The methods for solving will make use of Macaulay's method the same as the current `Beam` module, but with a modification to support two dimensions. 

1. **Modify existing `Beam` (qz)**: This class needs to be modified to support additional boundary conditions that arise form members being connected to each other at an angle.

2. **New Beam class (qx)**: This class will handle the displacement in the x direction  
   
3. **New Structure2D Class**:  This class will serve as an interface between the existing beam class for qz and the newly added beam class for qx.

Existing code (grey), New code (green)
![image](https://github.com/user-attachments/assets/d6d16b96-2c9a-4a1d-a548-97ac1d8b456a)

If you have any questions please let me know.
