# 29674: wrong result: `solveset(sin(exp(x)), x, domain=S.Reals)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29674](https://github.com/sympy/sympy/issues/29674) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-12 |
| **Updated** | 2026-09-22 |

## Body

sympy commit hash: d9a9cd995650088a237d13e459b10f5da9cfa928 (current master)
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: solveset(sin(exp(x)), x, domain=S.Reals)
Out[1]: {log(2⋅n⋅π) │ n ∊ ℤ} ∪ {log(2⋅n⋅π + π) │ n ∊ ℤ}
```

expected result:
```markdown
{log(n⋅π) │ n ∊ ℕ}
```

ℕ = {1, 2, 3, …}
