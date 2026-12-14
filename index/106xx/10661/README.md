# 10661: ufuncify a vector function returns in an error message

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10661](https://github.com/sympy/sympy/issues/10661) |
| **State** | open |
| **Labels** | `matrices`, `utilities.lambdify` |
| **Opened** | 2016-02-23 |
| **Updated** | 2019-03-20 |

## Body

Hiello all, I am new to SymPy, so this issue will be probably easy to solve  - I try to use `ufuncify` on a vector function. The same line with `lambdify` works, but with `ufunficy` I get the following error message:
`CodeGenArgumentListError: ('out_817415551552344190', [<sympy.utilities.codegen.OutputArgument object at 0x7f8da54dccd0>])`
The full description of this issue is one Stackoverflow - 
[http://stackoverflow.com/q/35537882/2051572](url)

