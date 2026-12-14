# 2647: Matrix.simplify() does not return self, breaks chain of methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2647](https://github.com/sympy/sympy/issues/2647) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2013-12-02 |
| **Updated** | 2019-04-28 |

## Body

As the method `.simplify()` of Expressions return the expression itself, it's fairly straightforward to do things like this:

```
expr.collect(x).simplify().expand()
```

However, for matrices `.simplify()` does not return `self` so it prevents me from chaining methods. In interactive mode, for example, I need an extra variable to show a simplified matrix. In case there is not a specific purpose for this method to behave like this in this particular case, I suggest that it is consistent with other objects in SymPy.

