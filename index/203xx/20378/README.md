# 20378: A number as line color gives wrong color in plot legend

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20378](https://github.com/sympy/sympy/issues/20378) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-11-03 |
| **Updated** | 2021-06-02 |

## Body

The following example gives the wrong line color in the legend for `cos(x)`:
```python
import sympy as sp
from sympy.plotting import plot
x = sp.symbols('x')
p = plot(sp.sin(x), sp.cos(x), legend=True, show=False)
p[1].line_color = 1
p.show()
```
The result is:
![image](https://user-images.githubusercontent.com/21648/98021014-0b1bb600-1e04-11eb-8a62-e575b11b7d95.png)

This is on Sympy 1.6.2, both within JupyterLab 2.2.9 or from the REPL with the TkAgg backend.
