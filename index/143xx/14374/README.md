# 14374: Should 0 times a Quantity keep the units that the Quantity had? 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14374](https://github.com/sympy/sympy/issues/14374) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2018-03-03 |
| **Updated** | 2023-11-10 |

## Body

The current behavior is that multiplying anything (except an infinite quantity) by 0 returns 0 itself. ([Relevant code](https://github.com/sympy/sympy/blob/master/sympy/core/mul.py#L596)).
```
>>> from sympy.physics.units import meter
>>> 0*meter
0
```
Should this be changed so that the result is 0 meters, instead of unitless 0? This was asked on Stack Overflow ([Why doesn't sympy support units with 0 magnitude?](https://stackoverflow.com/q/49084526)) and seems to make sense to me. 
