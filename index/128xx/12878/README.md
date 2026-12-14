# 12878: How can I know what rules are used to simplify a expression?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12878](https://github.com/sympy/sympy/issues/12878) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2017-07-03 |
| **Updated** | 2019-03-06 |

## Body

expr = sympify('(sin(a))^2 + (cos(a))^2')
expr = simplify(expr)
print(expr) # 1

I have a lot of expressions to simplify, such as '(sin(a))^2 + (cos(a))^2', but how can I know what rules are used to simplify a expression?

 I appreciate your help! Thank you!
