# 21777: Plot function shows negative values above origin

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21777](https://github.com/sympy/sympy/issues/21777) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-07-25 |
| **Updated** | 2021-10-15 |

## Body

```
from sympy import symbols
from sympy.plotting import plot
x=symbols('x')
plot(x/7-22/7, (x, 0, 10), show=True)
```
![plotttt](https://user-images.githubusercontent.com/50932406/126888987-389a7a62-043a-4861-a5a6-9598f406e755.png)
Here the plot returned shows negative values on the y-axis above origin.
