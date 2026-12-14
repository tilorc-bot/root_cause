# 30599: `integrate(1 / (1 + exp(n * x)), x, manual=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30599](https://github.com/sympy/sympy/issues/30599) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-27 |
| **Updated** | 2026-11-29 |

## Body

sympy commit hash: d701e5949291fcff55903d13dd2b711d75d4ee42

---

```python
In [1]: x, n = symbols('x n')

In [2]: str(integrate(1/(1 + exp(n*x)), x, manual=True))
Out[2]: '-2*atanh(2*exp(n*x) + 1)/n'
# not the most appropriate result

In [3]: integrate(1/(1 + exp(n*x)), x, manual=True).subs(n, 0)
Out[3]: zoo
# expected result = x/2
```
