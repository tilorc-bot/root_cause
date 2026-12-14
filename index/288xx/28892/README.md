# 28892: Expectation of Binomial R.V.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28892](https://github.com/sympy/sympy/issues/28892) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2026-01-05 |
| **Updated** | 2026-02-03 |

## Body

The expectation of a binomial RV should be `n*p`, yet I'm getting a different result:

```python
from sympy.stats import Binomial, E
from sympy import symbols

n = symbols('n', positive=True, integer=True)
p = symbols('p', positive=True)
X = Binomial('X', n, p)
E(X)
```

<img width="348" height="81" alt="Image" src="https://github.com/user-attachments/assets/79c32391-556c-4500-a466-28b7180a0a6c" />

Simplifying this just expands the "n choose k" term. I'm using the latest release on python 3.13. 
