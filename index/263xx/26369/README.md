# 26369: Why aren't all simplification functions also methods?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26369](https://github.com/sympy/sympy/issues/26369) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-03-18 |
| **Updated** | 2024-03-20 |

## Body

For instance, why is `powsimp()` a function and a method for (at least most) symbolic expressions, but `expand_power_exp()` is only a function? I often find myself "stabbing" at methods only to learn they are functions, only. I think methods are particularly nice for method chaining, which I find very convenient. 

Is there a good reason I'm missing for why all the simplification functions aren't also methods? Thanks!
