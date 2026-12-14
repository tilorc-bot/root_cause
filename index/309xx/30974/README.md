# 30974: manualintegrate(x**2*sec(2*x + 1), x) raises ValueError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30974](https://github.com/sympy/sympy/issues/30974) |
| **State** | open |
| **Labels** | `integrals.manualintegrate` |
| **Opened** | 2026-11-06 |
| **Updated** | 2026-11-06 |

## Body

  ```python
  from sympy import *
  from sympy.integrals.manualintegrate import manualintegrate

  x = Symbol('x')
  manualintegrate(x**2*sec(2*x + 1), x)
  ```
  ```
  ValueError: Exceeds the limit (4300 digits) for integer string conversion
  ```
  `x**2*sec(x)` works. This started with ed5e2f9b47; before it, the call returns in about 0.3 seconds.
  It seems integration by parts and the linear substitution in `test_subterm` keep looping, and the coefficient inside `sin` grows each time (2, 8, 2048, 8796093022208, ...) until it has thousands of digits.
  Tested on master (337a57463b). I'd like to work on a fix.
