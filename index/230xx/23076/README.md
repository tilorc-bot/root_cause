# 23076: The "forcelist" in LagrangesMethod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23076](https://github.com/sympy/sympy/issues/23076) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2022-02-15 |
| **Updated** | 2022-04-14 |

## Body

Hello, I have a problem when using class `LagrangesMethod`.


From this [link](https://docs.sympy.org/latest/modules/physics/mechanics/lagrange.html?highlight=non%20conservative), I find these:
> If there are any **non-conservative forces or moments** acting on the system, they must also be supplied as keyword arguments in a list of 2-tuples of the form (Point, Vector) or (ReferenceFrame, Vector) where the Vector represents the non-conservative forces and torques. 

And from this [link](https://docs.sympy.org/latest/modules/physics/mechanics/examples/lin_pend_nonmin_example.html?highlight=lagrangesmethod), I find these codes:
> //The force on the system is just gravity, at point P.
> **R = m * g * N.x**
> Lag = Lagrangian(N, pP)
> LM = LagrangesMethod(Lag, [q1, q2], hol_coneqs=f_c, **forcelist=[(P, R)]**, frame=N)

And my problem is: 
 In the first link, we know that only the non-conservative force would be supplied to `LagrangesMethod`. But gravity is conservative force, isn't it?

