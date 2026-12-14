# 19195: `minpoly` is slow on python3

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19195](https://github.com/sympy/sympy/issues/19195) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2020-04-26 |
| **Updated** | 2020-04-26 |

## Body

`minpoly` is slow on python3
```
time python3 sympy_debug.py

real	0m3.442s
user	0m3.402s
sys	0m0.040s
```
`sympy_debug.py`
```python
from sympy import minpoly

minpoly('sqrt(1 + 2**(1/5)) + 2**(1/5)*sqrt(1 + 2**(1/10))')
```

_Originally posted by @czgdp1807 in https://github.com/sympy/sympy/pull/2845#issuecomment-619503059_
