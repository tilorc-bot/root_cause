# 10041: Better form for integrate(sec(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10041](https://github.com/sympy/sympy/issues/10041) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-10-26 |
| **Updated** | 2015-10-26 |

## Body

Python 2.7, Sympy 0.7.6 on Mac OS X 10.11 from Anaconda installation.
I calculate the integrate of secant of x:
integrate(sec(x)) = -log(sin(x) - 1)/2 + log(sin(x) + 1)/2.
The derivative of this function is correctly sec(x) but the domain of the first logarithm does not work because sin(x)-1 ≤ 0.
The correct answer (for real numbers) is
integrate(sec(x)) = -log(1 - sin(x))/2 + log(sin(x) + 1)/2.
Or, at least, it should suggest that there are two possible solutions.
I thought that the issue is in the implementation of the sec class but if I use 1/cos(x) the result is the same.
Sorry if the issue was already treated somewhere and I wasn't able to find it.
e.

