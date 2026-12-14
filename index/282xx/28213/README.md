# 28213: ValueError: Absolute values cannot be inverted in the complex domain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28213](https://github.com/sympy/sympy/issues/28213) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2025-07-05 |
| **Updated** | 2026-02-08 |

## Body

I'm trying to solve the following (note, this is a programmatically generated intermediate step in my process, so I can't just eliminate the Abs willy-nilly):

```python
def test_error():
    from sympy import Abs, sin, cos, symbols
    from sympy.solvers.solveset import solveset_real
    t1, t2, t3, u1, u2, u3 = symbols('t1 t2 t3 u1 u2 u3', real=True)
    solveset_real(sin(t1)*cos(t3) + sin(t2)*sin(t3)*cos(t1) - (sin(t2)*sin(u3)*cos(t1)*cos(t2)/Abs(cos(t2)) + cos(u3)*Abs(sin(t1))), u3)
```

raises the following:

> ValueError: 
Absolute values cannot be inverted in the complex domain.

This is perplexing since I've both specified that all the variables are **real**, and called **solveset_real**. Why is it complaining about complex numbers?

Furthermore, why would `Abs` need to be inverted in the first place, given that I am solving for **u3** which is not enclosed in absolute values bars at all? (Unless it means "inverted" in the sense of taking the -1 power?)
