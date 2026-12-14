# 25241: Solveset for higher degree polynomial taking a long time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25241](https://github.com/sympy/sympy/issues/25241) |
| **State** | open |
| **Labels** | `Performance`, `assumptions`, `solvers.solveset` |
| **Opened** | 2023-06-15 |
| **Updated** | 2023-06-15 |

## Body

Hello,

I've encountered a problem for some slightly more complex equations (a few cases of quartics) where `sympy` fails to provide a result and is pretty much taking an indefinite amount of time to evaluate...

Below is an example of such a scenario:
```py
from sympy import Symbol, Eq, solveset

x = Symbol('x')
f = Eq(-2*x**4 + 2*x**2 + 3*x, 1)
return solveset(f)
```
I have tried evaluating with `N()` and changing the domain to only `Reals` with no change.

However, the `solve` function over `solveset` returns similar solutions at least for the above piece of code, and is almost instantaneous and that's the part that baffles me the most.

What's the difference? I thought solveset was supposed to be better, am I missing something? What can I do/what should I use then.
