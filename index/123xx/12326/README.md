# 12326: Why does `solve` sometimes fail, if the equation is in a list?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12326](https://github.com/sympy/sympy/issues/12326) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2017-03-16 |
| **Updated** | 2019-03-12 |

## Body

This is a copy of my question on Stack Overflow: http://stackoverflow.com/questions/42818086/sympy-why-does-solve-sometimes-fail-if-the-equation-is-in-a-list

***

According to the [SymPy documentation on `solve`](http://docs.sympy.org/dev/modules/solvers/solvers.html#sympy.solvers.solvers.solve), the first argument can be:

> * a single Expr or Poly that must be zero,
> * an Equality
> * a Relational expression or boolean
> * iterable of one or more of the above

However, sometimes it does make a difference, if it's `solve(equation, x)` or `solve([equation], x)`. `[equation]` should be an iterable of `equation`, right? And I'm really confused about why it's only sometimes an issue.

**You can see my problem in the following MCVE:**

    from sympy import *
    x, y = symbols("x y")

    def test_sympy_solve(equation):
        print("For given equation", equation, "...")
        print("... solve(equation, x) finds", len(solve(equation, x)), "solutions")
        print("... solve([equation], x) finds", len(solve([equation], x)), "solutions\n")

    test_sympy_solve(Eq((x + 1)**2 - 1, y))
    test_sympy_solve(Eq((x + 1)**3 - 1, y))

**The output is:**

    For given equation Eq((x + 1)**2 - 1, y) ...
    ... solve(equation, x) finds 2 solutions
    ... solve([equation], x) finds 2 solutions

    For given equation Eq((x + 1)**3 - 1, y) ...
    ... solve(equation, x) finds 3 solutions
    ... solve([equation], x) finds 0 solutions

`Eq((x + 1)**2 - 1, y)` gets two solutions both times, `Eq((x + 1)**3 - 1, y)` does not. What's going on here?

