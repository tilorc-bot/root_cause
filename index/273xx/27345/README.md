# 27345: Vector module not working with `collect` and `limit`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27345](https://github.com/sympy/sympy/issues/27345) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2024-12-04 |
| **Updated** | 2024-12-06 |

## Body

I am trying to find the limit of a vector field when approaching a certain coordinate, as demonstrated by the following simplified snippet:

```python
from sympy import *
from sympy.vector import *

C = CoordSys3D("C")
expr = C.x*C.i + C.j

result = expr.limit(C.x, 0)
```
I expect the result to be `C.j`, but instead I get the error `TypeError: 0 cannot be interpreted correctly` from [this line](https://github.com/sympy/sympy/blob/75a7787f2eb3176b5ea17503ee8fff14f3de9102/sympy/vector/basisdependent.py#L200-L201).

This happens because `limit` internally calls the `collect` function, which tries to add the basis vectors `C.i` or `C.j` to an expression in
[line 450](https://github.com/sympy/sympy/blob/75a7787f2eb3176b5ea17503ee8fff14f3de9102/sympy/simplify/radsimp.py#L450), which was previously initialized with `S.Zero` in [line 412](https://github.com/sympy/sympy/blob/75a7787f2eb3176b5ea17503ee8fff14f3de9102/sympy/simplify/radsimp.py#L412).

Therefore, the error boils down to the "problem" that you can't add a vector to zero:
```python
C.j + 0 # -> TypeError: 0 cannot be interpreted correctly
```

I know that the addition of a vector and a scalar is not defined/possible, but in the present case of addition to zero, e.g. doing nothing, it might make sense to handle this case explicitly?
