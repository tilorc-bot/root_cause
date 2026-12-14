# 12561: solve() with Dummy(real=True) outputs non-reals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12561](https://github.com/sympy/sympy/issues/12561) |
| **State** | open |
| **Labels** | `assumptions`, `solvers.solve` |
| **Opened** | 2017-04-19 |
| **Updated** | 2021-01-09 |

## Body

Input requests real results only:

	import sympy
	x = sympy.Dummy('x', real=True)
	for r in sympy.solve(x ** 3 - x + 1, x):
		print(r.evalf())

Output still contains non-real numbers:

	0.662358978622373 + 0.562279512062301*I
	0.662358978622373 - 0.562279512062301*I
	-1.32471795724475
