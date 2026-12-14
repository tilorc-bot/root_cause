# 13323: Weird behavior with Wild replace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13323](https://github.com/sympy/sympy/issues/13323) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-09-18 |
| **Updated** | 2019-02-28 |

## Body

Originally reported at https://github.com/JuliaPy/SymPy.jl/issues/186

```py
>>> a = Wild('a')
>>> var('b c d e f g')
(b, c, d, e, f, g)
>>> phrase = c * d / e
>>> eq = b * c * d / e + f
>>> eq.replace(a*phrase, a*g)
b*e*e**(-e*g/(c*d))*g + f
```

The desire was to get `b*g + f`. `subs` does this just fine, but I think the replace call should also work. The result is correct (if you replace `g` with `phrase` you get the original expression back), but why did it introduce a power? 
