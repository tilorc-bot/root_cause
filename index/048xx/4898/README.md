# 4898: Replace exp(x) with E**x internally

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4898](https://github.com/sympy/sympy/issues/4898) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2010-01-26 |
| **Updated** | 2021-11-19 |

## Body

```
Me:
"I think things might be easier if exp(x) just returned E**x, the same way that sqrt(x) is just a shortcut to
x**(1/2) [see issue 3489 ].  It would probably require a bit of work to change though."

Chris:
"I would *love* to see this change [from exp(x) to E**x]...there's a lot of code that is written as a work 
around for this dichotomy (exp(x) being a function instead of a power). Not sure I
can tackle it right now, though."

Vinzent:
"We need also stuff like .rewrite(exp), but this should not be a problem."

(see issue 4865 )

So basically, we should change exp(x) to return E**x (the Pow), which would make checking for a power 
much easier.  Checking for an exponential is as easy as checking expr.is_Pow and expr.base == E.  

A note when fixing this.  It isn't enough to just change the code and fix the tests.  If code has

if expr.is_Pow or type(expr) == exp:

or one of the dozen equivalents, it will still work, but will be completely unnecessary and thus confusing to 
keep the type(expr) == exp part.  So it will require some care (and also a bit of work, though nothing too 
difficult, I think).
```

Original issue for #4898: http://code.google.com/p/sympy/issues/detail?id=1799
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4865, #6933, #3489

