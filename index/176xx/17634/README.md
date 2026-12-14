# 17634: polynom division with refine

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17634](https://github.com/sympy/sympy/issues/17634) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-09-19 |
| **Updated** | 2021-01-18 |

## Body

I tried to do some simplification (on [live.sympy.org](https://live.sympy.org/)) with `refine`, but couldn't get it to work. It seems to boil down to this:
```
refine((1-x**2)/(1-x),Q.real(x))
```
gives back `(1-x**2)/(1-x)`,    
while
```
simplify((1-x**2)/(1-x))
```
correctly simplifies it to `x+1`.

Maybe I'm just not understanding this correctly, as I'm relatively new to sympy - but shouldn't refine also simplify that expression?

I want to use `refine` because I actually have expressions of the form
```
refine(sqrt(1-x**2)/sqrt(1-x), Q.positive(1-x) & Q.positive(1-x**2))
```
where I don't think I can use `simplify`, because I can't tell sympy, that the root is positive.
