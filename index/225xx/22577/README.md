# 22577: `Add` is doing term sorting when `evaluate=False`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22577](https://github.com/sympy/sympy/issues/22577) |
| **State** | open |
| **Labels** | `core`, `printing`, `unevaluated` |
| **Opened** | 2021-11-30 |
| **Updated** | 2021-12-31 |

## Body

While trying to help on [this SO question](https://stackoverflow.com/questions/70172899/is-there-a-way-to-replace-a-variable-with-a-value-in-a-sympy-function-without-au/70174036?noredirect=1#comment124049479_70174036), I came across a problem. `Add` rearranges terms and I can't find a way to stop it.

According to the docs:
https://github.com/sympy/sympy/blob/681d5c6431c961cfe3b3a91d7086a3236ba39238/sympy/core/add.py#L100-L113

But the following all produce `x + y + 2` or `2 + x + y`:

```python
from sympy import *
from sympy.core.add import _unevaluated_Add

x, y = symbols("x y")
print(Add(y, x, 2))
print(Add(y, x, 2, evaluate=False))
with evaluate(False): print(Add(y, x, 2))
print(_unevaluated_Add(y, x, S(2)))
print(Add(UnevaluatedExpr(y), UnevaluatedExpr(x), UnevaluatedExpr(2)))
print(Add(UnevaluatedExpr(y), UnevaluatedExpr(x), UnevaluatedExpr(2), evaluate=False))
```

Desired output: at least one should print `y + x + 2`
