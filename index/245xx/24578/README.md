# 24578: Max/Min don't simplify multiplication by a common value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24578](https://github.com/sympy/sympy/issues/24578) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2023-01-23 |
| **Updated** | 2023-04-20 |

## Body

```py
>>> a, b, c, d = symbols('a b c d', real=True)
>>> Max(2*a, 2*b).simplify()
Max(2*a, 2*b)
```
but I expected to get `2*Max(a, b)`.
This should work when the common part pulled out is positive, and should also apply to `Min`.
If on the other hand we know the common part is negative, it should swap the operation, e.g. `Max(-a, -b).simplify() == -Min(a, b)`.
This simplification is true for reals, although I'm not sure what about extended reals or other weird objects.

Another possible simplification Max/Min don't currently apply is:
```py
>>> Max(a + c, b + c).simplify()
Max(a + c, b + c)
```
which can be replaced by `Max(a, b) + c` (or vice versa for `.expand()`), because addition is distributive over `max`.
Using it we would also expand `Max(a, b) + Max(c, d)` to `Max(a + c, a + d, b + c, b + d)`,
similar to how `(a + b)*(c + d)` expands to `a*c + a*d + b*c + b*d`.

There are more examples of distributivity on [Wikipedia](https://en.wikipedia.org/wiki/Distributive_property#Other_examples) which might be useful to check that sympy has all of them.
