# 25127: a possible rounding bug on a Float type

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25127](https://github.com/sympy/sympy/issues/25127) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2023-05-10 |
| **Updated** | 2023-05-12 |

## Body

`Float` types  with round may give an  incorrect result.
```python
from sympy import *
a=Float("-5.48")
b=Float("-4.67")
ra=round(a,1)
rb=round(b,1)
print(ra,rb,ra+rb)
```
Expected output
```
-5.5 -4.7 -10.2
```
Actual output
```
-5.5 -4.7 -10.
```

`float` types with round works well.

```python
a=float("-5.48")
b=float("-4.67")
ra=round(a,1)
rb=round(b,1)
print(ra,rb,ra+rb)
```
Actual output
```
-5.5 -4.7 -10.2
```

