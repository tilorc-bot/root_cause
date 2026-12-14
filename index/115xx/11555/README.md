# 11555: `clear_cache` leads to wrong results of `count` in 0.7.4.1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11555](https://github.com/sympy/sympy/issues/11555) |
| **State** | open |
| **Labels** | `Could Close`, `core.cache` |
| **Opened** | 2016-08-29 |
| **Updated** | 2019-03-14 |

## Body

I found a rather strange and annoying bug in SymPy 0.7.4.1 that is gone in SymPy 1.0, but I am unsure whether the underlying problem is actually fixed or the symptoms have just shifted. It is probably related to [this issue](http://github.com/sympy/sympy/issues/7687) but I am not sure. Hence I am reporting it here to leave a paper trail:

Here is a minimal non-working example. The assertion in the last line should not fail but does:

``` Python

from sympy.core.cache import clear_cache
import sympy

expression = sympy.Function("f")(42)
clear_cache()
assert expression.count(sympy.Function("f")) == 1

```

