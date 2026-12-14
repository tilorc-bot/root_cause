# 12562: solve() with Dummy(real=True) suppresses reals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12562](https://github.com/sympy/sympy/issues/12562) |
| **State** | open |
| **Labels** | `floats`, `solvers.solve` |
| **Opened** | 2017-04-19 |
| **Updated** | 2021-01-09 |

## Body

Floating-point confuses SymPy into thinking there's an imaginary component:

	import sympy
	def f(t): return t ** 3 / 20.0 -  t ** 2 * 2 / 3 + t * 9 / 5 - 1
	print(sympy.solve(f(sympy.Dummy('s'))))
	print(sympy.solve(f(sympy.Dummy('t', real=True))))

Output:

	[0.754429249397174 + 0.e-20*I, 2.67737505573157 + 0.e-22*I, 9.90152902820459 - 0.e-21*I]
	[]
