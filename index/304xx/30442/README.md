# 30442: `manualintegrate` / wrong result: `integrate(-1/(cot(x + pi/4)*cot(2*x + pi/4) - 1), (x, pi/6, pi/4), manual=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30442](https://github.com/sympy/sympy/issues/30442) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-08 |
| **Updated** | 2026-09-09 |

## Body

sympy commit hash: 3cbbd286f761fce70f38a94d982b6f485cfd4fd3 (current master)
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: Integral(-1/(cot(x + pi/4)*cot(2*x + pi/4) - 1), (x, pi/6, pi/4)).evalf(5)
Out[1]: 0.24642

In [2]: integrate(-1/(cot(x + pi/4)*cot(2*x + pi/4) - 1), (x, pi/6, pi/4), manual=True).evalf(5)
Out[2]: 0
expected result = 0.24642
```

