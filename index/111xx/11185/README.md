# 11185: Plot: axis_center=(x, y) does not work together with xscale='log'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11185](https://github.com/sympy/sympy/issues/11185) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-06-01 |
| **Updated** | 2019-08-20 |

## Body

Using axis_center=(x0, y0) together with xscale='log' in sympy.plot does not produce the expected results. For instance

```
import sympy as sym
t = sym.symbols('t')
sym.plot(sym.exp(t), (t,1,10), xscale='log', axis_center=(5, 0))
```

Generates  an empty image in Jupyter, in IPython the horizontal axis is missing. Using a linearly scaled x-axis works fine

`sym.plot(sym.exp(t), (t,1,10), axis_center=(5, 0))`

