# 12968: No support for Eq(f(x + T), f(x)) match

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12968](https://github.com/sympy/sympy/issues/12968) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-07-14 |
| **Updated** | 2019-03-06 |

## Body

It's ok to do the following code,
x = Wild('x')
T = Wild('T')
pattern = Eq(cos(x + T), cos(x))
expr = Eq(cos(x+2*pi, evaluate=False), cos(x, evaluate=False), evaluate=False)
d = expr.match(pattern)
print(d)

but it's not ok to do:
x = Wild('x')
T = Wild('T')
pattern = Eq(f(x + T), f(x))
expr = Eq(cos(x+2*pi, evaluate=False), cos(x, evaluate=False), evaluate=False)
d = expr.match(pattern)
print(d)

Can you guys support that?


