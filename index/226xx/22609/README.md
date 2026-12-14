# 22609: Plot: labelling multiple expressions at once

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22609](https://github.com/sympy/sympy/issues/22609) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-12-05 |
| **Updated** | 2021-12-06 |

## Body

With SymPy 1.9,  the code
```python
import sympy as sp
x = sp.Symbol('x')
f = x
g = 2*x

p = sp.plot(f, g, label=('f','g'), show=False)
p.legend = True
p.show()
```
gives:
![Screenshot from 2021-12-05 16-14-00](https://user-images.githubusercontent.com/21648/144752377-e32252de-117c-4064-88d1-e38068f24345.png)

It might be more useful in this case if the elements of the `label` argument were used as separate labels for the printed expressions.

The current workaround is
```python
p = sp.plot(f, label='f', show=False)
p2 = sp.plot(g, label='g', show=False)
p.append(p2[0])
p.legend = True
p.show()
```
This creates the expected
![Screenshot from 2021-12-05 16-19-01](https://user-images.githubusercontent.com/21648/144752555-e795772c-5301-40f1-bf11-bc07123b5d20.png)

This issue is similar to @Davide-sd 's #21300.
