# 11739: solve(Eq(sin(a*x),cos(x)),x) produces incorrect answers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11739](https://github.com/sympy/sympy/issues/11739) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-10-17 |
| **Updated** | 2019-03-13 |

## Body

Running the above command: in Python 3.4, SymPy produces the correct answers, `[-I*log(-(1 - I)/(1 + I))/(a - 1), -I*log(-(1 - I)/(1 + I))/(a + 1)]`, along with two incorrect ones, `[pi, pi/a]`; in Python 2.7, this works fine and does not produce the erroneous answers.

