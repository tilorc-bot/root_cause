# 13106: subs cannot substitute expanded expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13106](https://github.com/sympy/sympy/issues/13106) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-08-10 |
| **Updated** | 2019-04-03 |

## Body

(1)
```python
x, t = symbols('x t')
expr = 2*(x+1)
expr.subs(x+1, t)
```

- **Expected result :** 2*t
- **Actual result :** 2*x + 2
- Possible fix (workaround) : factor expression before substitution, i.e. `factor(expr).subs(x+1, t)`

(2)
```python
x, y, t = symbols('x y t')
expr = 2*(x+1)/y
expr.subs((x+1)/y, t)
```

- **Expected result :** 2*t
- **Actual result :** (2*x + 2)/y
- Above fix (workaround) doesn't work
