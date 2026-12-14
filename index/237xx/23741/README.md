# 23741: Consistency in saving the velocity and acceleration in the physics.vector.point class

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23741](https://github.com/sympy/sympy/issues/23741) |
| **State** | open |
| **Labels** | `physics.vector` |
| **Opened** | 2022-07-08 |
| **Updated** | 2022-09-08 |

## Body

After having several conversations over time we have come to the conclusion that it would be good to make a decision and also universally implement it. The following is the case:
The [`Point`](https://github.com/sympy/sympy/blob/9a6104eab0ea7ac191a09c24f3e2d79dcd66bda5/sympy/physics/vector/point.py#L8) class uses three dictionaries to keep track of its state with respect to other points and reference frames. These dictionaries are the `_pos_dict`, `_vel_dict` and `_acc_dict`. These three are also related to each other with the time derivative. Now is the case that currently there has been m

There are currently some inconsistencies around saving velocities and accelerations to the dictionaries in the `Point` class.
The current situation for the `Point` class is the following. The only methods that directly change the dictionaries are:
| Method    | `self._pos_dict` | `self._vel_dict` | `self._acc_dict` | `other._pos_dict` | `other._vel_dict` | `other._acc_dict` |
|-----------|------------------|------------------|------------------|-------------------|-------------------|-------------------|
| `set_pos` |        +1        |         -        |         -        |         +1        |         -         |         -         |
| `set_vel` |         -        |        +1        |         -        |         -         |         -         |         -         |
| `set_acc` |         -        |         -        |        +1        |         -         |         -         |         -         |

The following table list the number of calls of each method that possibly change the dictionaries (method as row number of calls are the column)
| Method             | `set_pos` | `set_vel` | `set_acc` | `vel`       | `acc` |
|--------------------|-----------|-----------|-----------|-------------|-------|
| `locatenew`        |     1     |     -     |     -     |      -      |   -   |
| `vel`              |     -     |     1     |     -     |      -      |   -   |
| `acc`              |     -     |     -     |     -     | (1 (#23628) |   -   |
| `v1pt_theory`      |     -     |     1     |     -     |      2      |   -   |
| `v2pt_theory`      |     -     |     1     |     -     |      1      |   -   |
| `a1pt_theory`      |     -     |     -     |     1     |      1      |   2   |
| `a2pt_theory`      |     -     |     -     |     1     |      -      |   1   |
| `partial_velocity` |     -     |     -     |     -     |      n      |   -   |

As visible in the table above, the `acc` method is currently the only one sticking to the conservative not saving to the dictionary. In the process of making this table I noticed that some methods make unnecessary calls (i.e. `locatenew` calls `set_pos` two times) and at the end of each calculation `vel` and `acc` are used to retrieve the value from the dictionary (just after storing it).
Overall one can say there has been chosen for **a non reversible memory**, once set you should not change it anymore. However `acc` is currently the only one not saving its computed value.

The [`ReferenceFrame`](https://github.com/sympy/sympy/blob/9a6104eab0ea7ac191a09c24f3e2d79dcd66bda5/sympy/physics/vector/frame.py#L83) has a bit different setup. In short the only the `set_...` and `orient...` methods change the base dictionaries (i.e. `_dcm_dict`, `_ang_vel_dict`, `_ang_acc_dict`). Here it is notable that `_dcm` is the only one directly editing the `_dcm_dict` and that each `orient` method computes the angular velocity after using it. Also changes are in this case always made in `self` and `other`. As for the methods that request a `dcm`, these are stored in the cache dictionary `_dcm_cache` (cleared by `_dcm`).
| Changes          | `_dcm`  | `orient` methods | `set_ang_vel` | `set_ang_acc` | `dcm` | `ang_vel_in` | `ang_acc_in` |
|------------------|---------|------------------|---------------|---------------|-------|--------------|--------------|
| `_dcm` (is used) |    -    |        Use       |       -       |       -       |   -   |       -      |       -      |
| dcm              | Add/Del |     Indirect     |       -       |       -       |   -   |       -      |       -      |
| ang_vel          |    -    |        Add       |      Add      |       -       |   -   |       -      |       -      |
| ang_acc          |    -    |         -        |       -       |      Add      |   -   |       -      |       -      |
| cache            |  Clear  |         -        |       -       |       -       |  Add  |       -      |       -      |

Overal one can say that there has been chosen for **a reversible memory**, if one chooses to change a relationship the other existing relationships are reset. This is made possible using a cache dictionary. However in an example as shown below one can still kind of break the system. Note that only the angular velocity is broken, the dcm is still entirely correct and could only be broken by introducing loops, which give warnings.
```py
from sympy import *
from sympy.physics.mechanics import *

q1, q2, u1, u2 = dynamicsymbols('q1:3, u1:3')
A, B, C = symbols('A:C', cls=ReferenceFrame)
B.orient_axis(A, A.z, q1)
C.orient_axis(B, B.z, pi / 4)
mprint(C.ang_vel_in(A))  # q1'*A.z              possible_connecting_paths=1
C.orient_axis(B, B.z, q2)
mprint(C.ang_vel_in(A))  # q1'*A.z + q2'*B.z    possible_connecting_paths=1
C.set_ang_vel(A, C.ang_vel_in(A).subs({q1.diff(): u1, q2.diff(): u2}))
mprint(C.ang_vel_in(A))  # u1*A.z + u2*B.z      possible_connecting_paths=2
C.orient_axis(B, B.z, pi / 4)
mprint(C.ang_vel_in(A))  # u1*A.z + u2*B.z      possible_connecting_paths=2
```
Before we go further one should note that the relationship between different relationships is quite different between reference frames and points. Biggest change is that a reference angular velocity is expressed with respect to another reference frame, while the velocity of a point is not expressed with respect to another point, but with respect to a certain reference frame.

Overall, I would say that there are a few possible options to go with (for the `Point` class):
- Only the user saves velocities and acceleration to the dictionaries, using `set_vel`, `set_acc` and possibly also the `..pt_theory`
- All methods may store velocities/accelerations, and we do not support changing the system (like also shown in the example above)
- We use some kind of separate cache system, like the dictionary used in `ReferenceFrame` for the dcm

Personally I would recommend to go with the second option, since that is closest to what we currently have and also seems logical to me. A user should not redefine parts of the system, because tracing back the relationships will become too cumbersome. However I would recommend introducing a system check function in which the relationships on each level are checked for possible mistakes. The output of this function will probably be a serie of kinematical differential equations.
