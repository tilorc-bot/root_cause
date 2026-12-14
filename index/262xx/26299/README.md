# 26299: solveset returns complex results when real is specified.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26299](https://github.com/sympy/sympy/issues/26299) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2024-03-04 |
| **Updated** | 2024-03-04 |

## Body

```python
x = sp.symbols('x')

f = (x ** 3) - 3 * (x ** 2) - 3 * x + 6

roots = sp.solveset(f, x, domain=sp.Reals).args[1].args
	
print(roots[1].evalf())
float(roots[1].evalf())
``` 
1.16744919110854 + 0.e-70*I
TypeError: Cannot convert complex to float
