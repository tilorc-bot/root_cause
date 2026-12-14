# 26549: Display Function Cannot Combine Vector Arrows with Subscripts In Jupyter Notebooks

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26549](https://github.com/sympy/sympy/issues/26549) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-04-28 |
| **Updated** | 2024-04-28 |

## Body

I am using Sympy v1.9

![Screenshot from 2024-04-27 20-01-39](https://github.com/sympy/sympy/assets/90940891/eab23223-8519-4c1e-aa02-f6c56d398876)

```
display(Symbol('v\u20D7'))
v0,v0x=symbols('v_0 v_0x')
display(v0,v0x)
display(Symbol(f'{v0}\u20D7'))
```
As one can see, splicing a subscripted symbol into another symbol to add a vector on top simply puts the arrow above the subscripted zero.
