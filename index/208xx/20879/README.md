# 20879: pprint a quaternion seems not to be such pretty

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20879](https://github.com/sympy/sympy/issues/20879) |
| **State** | open |
| **Labels** | `algebras`, `printing`, `printing.pretty` |
| **Opened** | 2021-01-30 |
| **Updated** | 2021-03-14 |

## Body

I'm working with quaternion multiplication.
I try to print a quaternion in a pretty form but the result didn't to be such pretty
```python
from sympy import Quaternion
from sympy import sin, cos
from sympy import init_printing, pprint
from sympy.abc import alpha, beta, gamma

init_printing(use_unicode=True, use_latex="mathjax", num_columns=80)

qx = Quaternion(cos(alpha), sin(alpha), 0, 0)

pprint(qx)
```
The result in notebook cannot even convert alpha to a single Greek alphabet.
The output is `cos(alpha/2) + sin(alpha/2)*i + 0*j + 0*k`

That's wired. Any suggestings?
![无标题](https://user-images.githubusercontent.com/23056005/106362322-1461e380-635d-11eb-99ac-1dcce483f538.png)



