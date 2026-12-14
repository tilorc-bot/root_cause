# 3482: Implement function composition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3482](https://github.com/sympy/sympy/issues/3482) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2007-09-25 |
| **Updated** | 2021-11-19 |

## Body

bc.. This used to work, but it is not anymore:

> > > Composition(exp,log,exp,exp)('x')
> > > exp(exp(x))

Did you figure out how to easily work with unapplied functions and lambdas
in sandbox? See also the issue 3476 . And with unknown functions, like
"Function("f")"?

Let's toss it here and then implement the best solution in the trunk.

p. Original issue for "#3482":https://github.com/sympy/sympy/issues/3482: "http://code.google.com/p/sympy/issues/detail?id=383":http://code.google.com/p/sympy/issues/detail?id=383

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

p. Referenced issues: "#3476":https://github.com/sympy/sympy/issues/3476

