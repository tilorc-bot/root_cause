# 14030: Functions should list explicit keyword arguments when possible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14030](https://github.com/sympy/sympy/issues/14030) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-01-29 |
| **Updated** | 2023-10-05 |

## Body

Whenever possible, functions should list the explicit keyword arguments in their signature, rather than using `**kwargs`. Furthermore, if `**kwargs` is not passed through to anything, it should not be used. This makes the functions more self documenting to things like `help()` and `?` in IPython that show the signature, and it helps avoid silent typo errors. 

[This is an example of what I'm talking about](https://github.com/sympy/sympy/pull/13942/).

I noticed this for instance in `legendre_poly`, which has `**args` but only uses the `polys` flag, but I know there are plenty of other instances all over the codebase. 
