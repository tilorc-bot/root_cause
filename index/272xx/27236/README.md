# 27236: bug with limit() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27236](https://github.com/sympy/sympy/issues/27236) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `limits` |
| **Opened** | 2024-11-09 |
| **Updated** | 2026-03-28 |

## Body

from sympy import symbols, Piecewise, limit

```python
def main():
	x = symbols('x')
	f = Piecewise((1, x < 0), (-1, x >= 0))
	left_limit = limit(f, x, 0, '-')      
	right_limit = limit(f, x, 0, '+')   	
	lim = limit(f, x, 0)                	
	print("Left limit:", left_limit)         # output 1
	print("Right limit:", right_limit)    # output -1
	print("limit:", limit)                      # output -1
```
In mathematics, this piecewise function does not have a limit value at x=0, that is, the limit value should not exist, why does this output -1?
