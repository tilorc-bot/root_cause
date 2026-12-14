# 20404: Improve apply_support at location defined by decimal value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20404](https://github.com/sympy/sympy/issues/20404) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2020-11-09 |
| **Updated** | 2020-11-17 |

## Body

Currently if you add a support to a beam at a location defined by decimal value, such as

    b.apply_support(0.2,'fixed') # fixed, pin, roller

and you try to catch the symbols created by the method with

    M,R = symbols('M_0.2, R_0.2')

the code fails because method `apply_support`, when converting numerical value of location to a string in order to create symbols, maintains the trailing zeros. In order to make the code work the user should write something like

    M,R = symbols('M_0.200000000, R_0.200000000')

which is clearly counter-intuitive if not incorrect.

Trailing zeros are present because `loc` variable is converted to string after

    loc = sympify(loc)

This behaviour could be fixed either by:
- converting `loc` to string before `sympify`
- stripping trailing zeros after string conversion
- by changing the behaviour of `sympify` function

The second way could be obtained by replacing `str(loc)` with

    str(loc).rstrip('0') if loc > 0 else str(loc)

The following MWE, currently not working, would run correctly with the above fix:

```python
from sympy.physics.continuum_mechanics.beam import Beam
from sympy import symbols
E, I = symbols('E, I')
b = Beam(1, E, I)
b.apply_support(0.2, 'fixed') # fixed, pin, roller
b.apply_load(1, 0, 0)
M, R = symbols('M_0.2, R_0.2')
b.solve_for_reaction_loads(M, R)
b.load
b.reaction_loads
b.plot_loading_results(subs={E: 20E9, I: 3.25E-6})

```
