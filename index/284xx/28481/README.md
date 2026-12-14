# 28481: Speed up KanesMethod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28481](https://github.com/sympy/sympy/issues/28481) |
| **State** | open |
| **Labels** | `Performance`, `physics.mechanics` |
| **Opened** | 2025-10-18 |
| **Updated** | 2026-02-25 |

## Body

If I profile the following code with pyinstrument:

```python
from sympy.physics.mechanics import models
sys = models.n_link_pendulum_on_cart(20, True, True)
```
I get:

<img width="862" height="828" alt="Image" src="https://github.com/user-attachments/assets/4595d239-dc61-4939-a181-026c3570bd10" />

This shows that speeding up `Vector.dot`, `msubs`, `MutableDenseMatrix.binary_op_wrapper` (matrix multiply), `Point.acc`, etc. are places to focus on.
