# 16058: incorrect sigfigs in Latex output

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16058](https://github.com/sympy/sympy/issues/16058) |
| **State** | open |
| **Labels** | `printing`, `printing.latex` |
| **Opened** | 2019-02-24 |
| **Updated** | 2019-02-24 |

## Body

When printing a value where the requested sigfigs exactly match the decimal point the Latex formatter adds an extra zero. Normal output is correct.

This means that the Latex output is wrong in at least two cases:

- Implies higher than intended sigfigs: `10` to two sigfigs is `10.`, but the Latex output is `10.0` which implies three sigfigs
- When the result of a computation is rounded then the added `.0` means an absolutely incorrect value is emitted. For example, if the result of a computation is `20.2`, the Latex output to two sigfigs will be `20.0` which is worryingly incorrect!

Code to reproduce:
```python_
import sympy

ten = sympy.sympify('10')
print(ten.n(2))                # correct: 10. 
print(sympy.latex(ten.n(2)))   # INCORRECT: 10.0
print(sympy.latex(ten.n(1)))   # INCORRECT: 1.0 \cdot 10^{1}

x = sympy.sympify('2 * 10.1')
print(x.n(3))                  # correct: 20.2
print(x.n(2))                  # correct: 20.
print(sympy.latex(x.n(2)))     # INCORRECT: 20.0
```
