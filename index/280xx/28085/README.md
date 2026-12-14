# 28085: normal_ordered_form gives incorrect result when not expanded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28085](https://github.com/sympy/sympy/issues/28085) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2025-05-23 |
| **Updated** | 2026-01-05 |

## Body

These two calls should give the same output
```
from sympy.physics.quantum.operatorordering import normal_ordered_form
from sympy.physics.quantum import Dagger
from sympy.physics.quantum.boson import BosonOp

a_expr = BosonOp("a")
a_dagger_expr = cast("sp.Expr", Dagger(a_expr))

print(normal_ordered_form(a_expr * a_dagger_expr + a_expr * a_expr))
print(normal_ordered_form(a_expr * (a_dagger_expr + a_expr)))
```

