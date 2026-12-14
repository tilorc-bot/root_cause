# 27932: document the domain of expression expected to work with `lambdify` and raise a descriptive error if lambdify is not capable to translate the expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27932](https://github.com/sympy/sympy/issues/27932) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-04-10 |
| **Updated** | 2025-04-10 |

## Body

It is not currently clear that `lambdify` is not expected to support all symbolic expressions. When a symbolic expression fails to be lambdified, it would be helpful if there is an error message that says "please consider `expr.subs(args).evalf()` instead as a slower fallback". Documenting this alternative in docstrings, etc, and documented the related caveats could be helpful too.

## Edit! Below is the original bug report

I know there has been a lot of improvements to `lambdify` over the last 10 years, making it have more of the capabilities of `experimental_lambdify` without the cost of the incredibly ugly code in `experimental_lambdify`, but it seems there are still relatively easy expressions that `evalf` can deal with, but `lambdify` can not. Here is an example:

```
In [25]: Sum(1/x**4, (x, 1, oo)).evalf()
Out[25]: 1.08232323371114

In [26]: lambdify(y, Sum(1/x**y, (x, 1, oo)))(4)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[26], line 1
----> 1 lambdify(y, Sum(1/x**y, (x, 1, oo)))(4)

File <lambdifygenerated-11>:2, in _lambdifygenerated(y)
      1 def _lambdifygenerated(y):
----> 2     return (builtins.sum(x**(-y) for x in range(1, inf+1)))

TypeError: 'float' object cannot be interpreted as an integer

In [27]: experimental_lambdify((y,), Sum(1/x**y, (x, 1, oo)))(4)
Out[27]: Sum(x**(-4), (x, 1, oo))
```

Weirdly, even `experimental_lambdify` can not deal with it.
