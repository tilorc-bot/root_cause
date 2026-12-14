# 23571: `sympy.Tuple` is not an instance of `collections.abc.Sequence`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23571](https://github.com/sympy/sympy/issues/23571) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-06-02 |
| **Updated** | 2022-06-02 |

## Body

`isinstance(..., Sequence)` does not evaluate to `True` for `sympy.Tuple` as it does for the builtin `tuple`. Is this desired behaviour? It seems counterintuitive to me.

Input:

```
from collections.abc import Container, Sequence
import sympy

x = [1, 2, 3]
print(x, isinstance(x, Container), isinstance(x, Sequence))

x = (1, 2, 3)
print(x, isinstance(x, Container), isinstance(x, Sequence))

x = sympy.Tuple(1, 2, 3)
print(x, isinstance(x, Container), isinstance(x, Sequence))
```

Output:

```
[1, 2, 3] True True
(1, 2, 3) True True
(1, 2, 3) True False
```
