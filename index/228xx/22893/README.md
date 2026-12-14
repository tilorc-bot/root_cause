# 22893: 'limit' in combination with 'positive=True' gives wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22893](https://github.com/sympy/sympy/issues/22893) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2022-01-20 |
| **Updated** | 2022-02-01 |

## Body

I have encountered a problem with the 'limit' function in combination with the 'positive=True' assumption on symbols. Here is a minimal example that reproduces the problem:

`a, b = symbols("a b", positive=True)`
`my_expr = (a * exp(-a*x) + b * exp(-b * x)) * exp(b * x)`
`limit(my_expr,x,oo)`

which returns

` oo`

while the result should be `b`, `a+b` or `oo`, depending on the sign of (b-a).

When the 'positive=True' assumption is removed, as in 

`a, b = symbols("a b")`
`my_expr = (a * exp(-a*x) + b * exp(-b * x)) * exp(b * x)`
`limit(my_expr,x,oo)`

the result is

`NotImplementedError: Result depends on the sign of -sign(a)`

which is OK, but actually the result depends on the sign of b-a only, not on the sign of a.

If the expression is expanded before evaluation, as in 

`a, b = symbols("a b", positive = True)`
`my_expr = (a * exp(-a*x) + b * exp(-b * x)) * exp(b * x)`
`limit(my_expr.expand(),x,oo)`

the result is 

`NotImplementedError: Result depends on the sign of sign(-a + b)`

which is the correct behavior from my point of view.



