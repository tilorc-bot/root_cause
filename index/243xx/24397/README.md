# 24397: sympify("E") unexpectedly returns something else than Symbol("E")

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24397](https://github.com/sympy/sympy/issues/24397) |
| **State** | open |
| **Labels** | `core.sympify`, `parsing` |
| **Opened** | 2022-12-16 |
| **Updated** | 2023-06-04 |

## Body

1. Running following python script:

```python
from sympy import symbols, sympify
expr_str = 'E*A*B*C*D*44/12'
A,B,C,D,E = symbols('A B C D E')
expr = sympify(expr_str)
expected = 10.2 * 43.070 * 19.41 * 0.99 * 44 / 12
print("expected result:", expected)
result = expr.evalf(subs={'A': '10.2', 'B': '43.070', 'C': '19.41', 'D': '0.99', 'E': '1'})
print("actual result:",result)
```

2. get the result:

```
expected result: 30953.317606200002
actual result: 84139.8407794549
```
3. So:
 expr.evalf get a wrong result.
