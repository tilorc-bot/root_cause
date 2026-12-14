# 13380: solve() does not expand summation() expressions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13380](https://github.com/sympy/sympy/issues/13380) |
| **State** | open |
| **Labels** | `concrete`, `solvers.rsolve` |
| **Opened** | 2017-10-02 |
| **Updated** | 2019-02-28 |

## Body

As discussed on stackoverflow, the 'solve()' function does not expand the 'summation()' expressions.

[https://stackoverflow.com/questions/46521521/sympy-version-1-1-1-solve-containing-summation](url)

As a consequence, for example, the zero transition of x in 
`summation(x + y(i), (i, 0, N))` cannot be determined with 'solve()'.

However, the zero transition of `summation(x, (i,0,N)) + summation(y(i),(i,0,N))` 
is properly found. 
