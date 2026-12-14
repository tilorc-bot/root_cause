# 22608: Plot should be smooth, but is jagged (has too few points)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22608](https://github.com/sympy/sympy/issues/22608) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-12-05 |
| **Updated** | 2022-01-04 |

## Body

With SymPy 1.9, the code
```python
import sympy as sp
x = sp.Symbol('x')
f = 1/x**2
sp.plot(f)
```
gives randomly jagged plots, like e.g
![Screenshot from 2021-12-05 15-34-56](https://user-images.githubusercontent.com/21648/144751399-95b8b1c3-eef8-4c65-8767-f1bb8bbec780.png)
.
This issue is different to #19837, because `xlim` is not used.

@boffi, @sylee957, Is it a duplicate of #19961? Or even of #19996, @Davide-sd?
