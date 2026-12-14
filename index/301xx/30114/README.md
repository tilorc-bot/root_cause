# 30114: wrong result: `solveset(Eq(asin(x), 2), x, domain=S.Reals)`, `solveset(Eq(acos(x), 4), x, domain=S.Reals)`, and more

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30114](https://github.com/sympy/sympy/issues/30114) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-22 |
| **Updated** | 2026-11-01 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

---

```python
In [1]: solveset(Eq(asin(x), 2), x, domain=S.Reals)
Out[1]: {sin(2)}
expected result = ∅

In [2]: solveset(Eq(asin(x), -2), x, domain=S.Reals)
Out[2]: {-sin(2)}
expected result = ∅

In [3]: solveset(Eq(acos(x), 4), x, domain=S.Reals)
Out[3]: {cos(4)}
expected result = ∅

In [4]: solveset(Eq(acos(x), -1), x, domain=S.Reals)
Out[4]: {cos(1)}
expected result = ∅

In [5]: solveset(Eq(atan(x), 2), x, domain=S.Reals)
Out[5]: {tan(2)}
expected result = ∅

In [6]: solveset(Eq(acot(x), 4), x, domain=S.Reals)
Out[6]: {cot(4)}
expected result = ∅

In [7]: solveset(Eq(asec(x), 4), x, domain=S.Reals)
Out[7]: {sec(4)}
expected result = ∅

In [8]: solveset(Eq(acsc(x), 2), x, domain=S.Reals)
Out[8]: {csc(2)}
expected result = ∅

In [9]: solveset(Eq(acosh(x), -1), x, domain=S.Reals)
Out[9]: {cosh(1)}
expected result = ∅

In [10]: solveset(Eq(asech(x), -1), x, domain=S.Reals)
Out[10]: {sech(1)}
expected result = ∅
```

