# 17944: Using keyword only arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17944](https://github.com/sympy/sympy/issues/17944) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2019-11-21 |
| **Updated** | 2023-03-11 |

## Body

Once we have dropped Python 2, we can use keyword only arguments for function definitions. This means a function like

```py
def simplify(expr, ratio=1.7, measure=count_ops, rational=False, inverse=False, doit=True, **kwargs):
```

can become 

```py
def simplify(expr, *, ratio=1.7, measure=count_ops, rational=False, inverse=False, doit=True, **kwargs):
```

(alternately you can add the keyword arguments after `**kwargs`). 

The extra `*` in the parameters list makes it so that the keywords have to be named explicitly when calling the function. So `simplify(expr, 1.6)` would no longer work. It would have to be `simplify(expr, ratio=1.7). The advantage of this is that it makes it easy to add new keyword arguments in the future without breaking compatibility. It also makes the function calls be more self-documenting.

An issue is that this is technically a backwards compatibility break for any existing function that we change. However, I think that calling keyword arguments by position is similar to using a private API, because there is never a guarantee that the arguments would stay in that order. 

Not all keyword arguments should be keyword-only. Sometimes a keyword argument is actually a positional argument with a default value. The ones that should be keyword-only are the ones that are actual flags or options to the function. For example, `dsolve` has the definition

```
def dsolve(eq, func=None, hint="default", simplify=True,
    ics= None, xi=None, eta=None, x0=0, n=6, **kwargs):
```

`func` is a keyword argument because it can be omitted, but it should not be keyword-only. I think `hint` also shouldn't be keyword-only, because including it as the third argument is used somewhat often, and is even documented as such. But the rest should be. 

This is somewhat related to https://github.com/sympy/sympy/issues/14030. 

Note that https://github.com/sympy/sympy/issues/17943 needs to be fixed (in particular, removing Python 2 from Travis) before this can be done. If you want to start work on it, you can, but the PR won't be mergeable until that happens. 
