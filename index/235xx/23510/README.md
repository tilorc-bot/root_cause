# 23510: solveset incorrectly returns EmptySet, should return ConditionSet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23510](https://github.com/sympy/sympy/issues/23510) |
| **State** | open |
| **Labels** | `floats`, `solvers.solveset` |
| **Opened** | 2022-05-17 |
| **Updated** | 2025-03-14 |

## Body

While converting some nuclear physics code from Maple to SymPy, I ran into a situation where solveset returned EmptySet when there was in fact a solution. The expression depended on a parameter B. The behaviour of solveset changed for B=14 versus B=15. 

I confirmed that solutions exist in both cases using nsolve. 

solveset found the solution for B=14 but not for B=15 in which case it returned EmptySet. According to the docs for solveset, it should return ConditionSet when it can't find a solution. 

I also used simplify on the expression, but this actually made matters worse. solveset returned EmptySet in both cases.

I've attached a script (debug_rwc_alam.py.txt ) to reproduce the bug. Here is the output it generated:
```
Python 3.10.0 (default, Oct 13 2021, 06:44:31) [Clang 12.0.0 (clang-1200.0.32.29)]
Type 'copyright', 'credits' or 'license' for more information
IPython 8.0.1 -- An enhanced Interactive Python. Type '?' for help.
PyDev console: using IPython 8.0.1
Python 3.10.0 (default, Oct 13 2021, 06:44:31) [Clang 12.0.0 (clang-1200.0.32.29)] on darwin
runfile('/Users/arthurryman/Documents/repositories/agryman/acmpy/src/acmpy/debug/debug_rwc_alam.py', wdir='/Users/arthurryman/Documents/repositories/agryman/acmpy/src/acmpy/debug')
==========Solving equation for B = 14 ==========
Success: nsolve solution = 19.676355436230185
Success: first solveset solution = 19.676355436230185
Error: solveset returns EmptySet after simplification
==========Solving equation for B = 15 ==========
Success: nsolve solution = 20.911495067823516
Error: solveset returns EmptySet
Error: solveset returns EmptySet after simplification
```

I'm using the latest SymPy from Pip. I've attached my requirements.txt file
[debug_rwc_alam.py.txt](https://github.com/sympy/sympy/files/8704513/debug_rwc_alam.py.txt)
[requirements.txt](https://github.com/sympy/sympy/files/8704516/requirements.txt)
.
