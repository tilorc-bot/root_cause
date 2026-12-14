# 7691: Make things like arg() easier to compute

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7691](https://github.com/sympy/sympy/issues/7691) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-07-04 |
| **Updated** | 2019-04-07 |

## Body

To compute the `arg(x**a)`, I had to do the following: `collect((a*log(x)).expand(complex=True).subs(sqrt(re(x)**2 + im(x)**2), abs(x)).subs(arg(abs(x)), 0).subs(re(x) + I*im(x), x), I)` (this is skipping a few steps, particularly that `x**a = exp(a*log(x))` and `arg(exp(z)) = im(z)`). 

There are several things that SymPy could be doing better here. To name a few:
- It should avoid `sqrt(re(x)**2 + im(x)**2)` in favor of `abs(x)`. 
- There should be a way to avoid unnecessary `re(x) + I*im(x)`. I can see why it does this, though, because it wants to expand things to look like `a + b*I` as much as possible. 
- It should know that `x**a = exp(a*log(x))`. Among other things, it should be possible to represent the latter, even if `a` has the assumptions on it so that the two are always equal. 
- There should be a better way to reduce `arg(abs(x))` to 0. Also, calling `im(b)` adds a term with this. It should be avoided.
- The real answer involves `2*pi*I*n`. It should be easy to add that in. 

