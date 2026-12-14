# 27675: A simple example of a wrong definite integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27675](https://github.com/sympy/sympy/issues/27675) |
| **State** | open |
| **Labels** | `floats`, `integrals` |
| **Opened** | 2025-03-02 |
| **Updated** | 2025-09-25 |

## Body

This is with sympy 1.13.1 (Python 3.13.1-64-bit, in Windows 11, JupyterLab 4.2.6)

```python
import sympy as sp
x = sp.symbols('x')
f = 2.06*(x+0.20)/(x+0.34)**2
sp.integrate(f, (x,0,1))
```
The result is 1027470902196437.5

![Image](https://github.com/user-attachments/assets/65aee565-520b-441d-85e6-2da8b49718a4)
