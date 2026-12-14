# 28666: `simplify` does not remove constants in `x² + 1 = y² + 1`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28666](https://github.com/sympy/sympy/issues/28666) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2025-11-28 |
| **Updated** | 2026-09-15 |

## Body

```python
import sympy as sp  # 1.14.0

x = sp.symbols("x", real=True)
y = sp.symbols("y", real=True)

display(sp.Eq(x + 1, y + 1).simplify())
display(sp.Eq(x**2 + 1, y**2 + 1).simplify())
```

$`x+1=y+1`$ simplifies to $`x=y`$ as expected, but $`x^2 + 1 = y^2 + 1`$ does not simplify to $`x^2 = y^2`$. Tested with version 1.14.0

<img width="782" height="454" alt="Image" src="https://github.com/user-attachments/assets/da2ac3e8-7385-4412-8715-59e516bd7b0f" />



[Addition by cps]

Multiplicative constants are handled better but still, symbolic constants representing finite signed quantities could also be handled:

<img width="560" height="454" alt="Image" src="https://github.com/user-attachments/assets/f43a8bc3-d8b1-47f0-a9fc-13a57e66740b" />
