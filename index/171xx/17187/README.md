# 17187: linearizer yields wrong equations following the pendulum tutorial with op_point=None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17187](https://github.com/sympy/sympy/issues/17187) |
| **State** | open |
| **Labels** | `Documentation`, `physics.mechanics` |
| **Opened** | 2019-07-13 |
| **Updated** | 2019-07-17 |

## Body

This is my first issue, so not all required information may be provided below.

OS: Arch Linux amd64
Python: 3.7 (using Jupyter Notebook)
Sympy Verison: community/python-sympy 1.4-1 installed from Arch Linux repository

I followed the tutorial on linearizers [here](https://docs.sympy.org/latest/modules/physics/mechanics/linearize.html)

After the linearization in an operating point using Lagrange's method [here](https://docs.sympy.org/latest/modules/physics/mechanics/linearize.html#id2), I ran the following code:
`A_lin, B_lin = sp.simplify(linearizer.linearize(A_and_B=True, op_point = None))` and expected the equation for the second state to be equivalent to the lagrange equation [computed here](https://docs.sympy.org/latest/modules/physics/mechanics/linearize.html#linearizing-lagrange-s-equations)

However, in my case, there is a cos(q1(t)) where a sin(q1(t)) should be. I would be most greatful, if you could try to reproduce this result and check, if this is a misunderstanding on my behalf or indeed a bug.

Attached is my Jupyter Notebook file as pendulum_tutorial.pdf.
[pendulum_tutorial.pdf](https://github.com/sympy/sympy/files/3388980/pendulum_tutorial.pdf)

