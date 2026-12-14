# 21660: Problem with adding support at location with decimal values

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21660](https://github.com/sympy/sympy/issues/21660) |
| **State** | open |
| **Labels** | `floats`, `physics.continuum_mechanics` |
| **Opened** | 2021-06-25 |
| **Updated** | 2021-11-22 |

## Body

from sympy import *
from sympy.physics.continuum_mechanics.beam import Beam
E, I = symbols('E, I')
b = Beam(9, E, I)
b.apply_load(-12, 9, -1)
b.apply_load(-50, 5, -2)
b.apply_load(-8, 0, 0, end=5)
b.apply_support(0, type='fixed')
b.apply_support(4.5, type='roller')
b.load


after adding the above load i am getting the following equation
𝑀0⟨𝑥⟩−2+𝑅0⟨𝑥⟩−1+𝑅4.50000000000000⟨𝑥−4.5⟩−1−8⟨𝑥⟩0−50⟨𝑥−5⟩−2+8⟨𝑥−5⟩0−12⟨𝑥−9⟩−1

how i am supposed to find the reaction forces with those trailing zeros?
please help

