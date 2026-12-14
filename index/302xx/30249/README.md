# 30249: wrong result: `limit(Piecewise((0, Ne(a, 0)), (x, True)), x, a, dir='+')` returns `a`; Expected = `0`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30249](https://github.com/sympy/sympy/issues/30249) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-12 |
| **Updated** | 2026-10-26 |

## Body

sympy commit hash: a98c96b0b87f34244439cc1acd93af2f5d454377

---

```python
In [1]: x, a = symbols('x a')

In [2]: limit(Piecewise((0, Ne(a, 0)), (x, True)), x, a, dir='+')
Out[2]: a
```

Expected = 0


---

Other comments:

```python
In [3]: limit(Piecewise((0, Ne(2026, 0)), (x, True)), x, 2026, dir='+')
Out[3]: 0
```

which is mathematically correct.

