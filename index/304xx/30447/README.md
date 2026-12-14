# 30447: `manualintegrate` / wrong result: `integrate(sqrt(1 - x**2) / (x**2 + 1), (x, -S.Half, S.Half), manual=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30447](https://github.com/sympy/sympy/issues/30447) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-09 |
| **Updated** | 2026-10-13 |

## Body

sympy commit hash: 3cbbd286f761fce70f38a94d982b6f485cfd4fd3 (current master)
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: Integral(sqrt(1 - x**2) / (x**2 + 1), (x, -S.Half, S.Half)).evalf(5)
Out[1]: 0.88948

In [2]: integrate(sqrt(1 - x**2) / (x**2 + 1), (x, -S.Half, S.Half), manual=True).evalf(5)
Out[2]: -3.5534 + 0.e-10⋅ⅈ
expected result = 0.88948
```

