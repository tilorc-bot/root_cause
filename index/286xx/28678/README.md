# 28678: *** AttributeError: 'StateSpace' object has no attribute 'var' during conversion of TransferFunctionMatrix to StateSpace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28678](https://github.com/sympy/sympy/issues/28678) |
| **State** | open |
| **Labels** | `physics.control` |
| **Opened** | 2025-12-01 |
| **Updated** | 2026-07-25 |

## Body

```python
from sympy import pprint
from sympy.abc import s
from sympy.physics.control.lti import StateSpace, TransferFunction, TransferFunctionMatrix

tf1 = TransferFunction(1, s + 1, s)
tf2 = TransferFunction(1, 2 * s + 1, s)
G_tf = TransferFunctionMatrix([[tf1], [tf2]])
pprint(G_tf)

# This line raises:
# *** AttributeError: 'StateSpace' object has no attribute 'var'
ss_sympy = G_tf.rewrite(StateSpace)

# Same for StateSpace(G_tf)
```

`sympy.__version__` = '1.14.0'
