# 15450: Unexpected behavior when matching Mul expressions containing noncommutative symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15450](https://github.com/sympy/sympy/issues/15450) |
| **State** | open |
| **Labels** | `Matching`, `NonCommutative` |
| **Opened** | 2018-11-04 |
| **Updated** | 2019-01-30 |

## Body

Working in `python 2.7.12` and `sympy 1.3` I get `None` printed when executing the following snippet:

```python
from sympy import *

a = Wild('a', commutative=False)
b = Wild('b', commutative=False)
c = Wild('c', commutative=False)
abc = a * b * c

i, j, k = symbols('i, j, k', commutative=False)
ijk = i * j * k

print(ijk.match(abc))
```

I would expect to match the noncommutative symbols of `abc` "pattern" to the ones of `ijk` "expression" and get something like:

```python
{a_: i, c_: k, b_: j}
```
Is this indeed the case? 

(if so this could be a quick fix in `Mul`'s `matches()` method with an extra `if`: this is the first time I am using this really cool package for expanding matrix expressions, so perhaps I  am missing something fundamental here). 

Thanks!


