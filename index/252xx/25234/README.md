# 25234: Adjust Scale of Pole Zero Plot for better understanding of poles and zeros

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25234](https://github.com/sympy/sympy/issues/25234) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control`, `plotting` |
| **Opened** | 2023-06-12 |
| **Updated** | 2023-09-07 |

## Body

Derived from this [comment](https://github.com/sympy/sympy/pull/25227#discussion_r1225778864) 
Consider a pole zero plot of `(-s -1+(s+1)**2)/(s+1)**3`
```
>>> from sympy import *
>>> from sympy.physics.control import *
>>> s = Symbol('s')
>>> tf = TransferFunction(-s-1+(s+1)**2,(s+1)**3,s)
>>> pole_zero_plot(tf)
```
![image](https://github.com/sympy/sympy/assets/90216905/5a787aa7-ce2c-4019-b73f-ba5113fe33ba)

```
>>> zeros, poles = pole_zero_numerical_data(tf)
>>> poles
array([-0.99999606-1.12808332e-05j, -1.00001174+2.23107876e-06j,
       -0.9999922 +9.04975441e-06j])
```
The plot is misleading because of the 1e-5 range of the imaginary axis. All the poles should be on the real axis line, but there must be some round off error in the imaginary parts.

This is a possible improvement , suggestions by others are welcome !

