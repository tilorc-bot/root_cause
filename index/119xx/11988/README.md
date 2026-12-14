# 11988: atan2-arg simplifies w/rewrite, but not automatically

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11988](https://github.com/sympy/sympy/issues/11988) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2016-12-27 |
| **Updated** | 2019-03-13 |

## Body

```
x,y = symbols('x y', real=True)
simplify(arg(x+y*I) - atan2(y,x))
```

That is not 0.  If you append .rewrite(arg) *or* .rewrite(atan2) it simplifies to 0.

I also noticed while playing with this that arg will not rewrite to atan directly.  You have to explicitly rewrite to atan2, then atan.
