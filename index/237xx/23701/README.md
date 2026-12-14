# 23701: Unevaluated "wrapper function" superclass

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23701](https://github.com/sympy/sympy/issues/23701) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-06-28 |
| **Updated** | 2022-08-28 |

## Body

From https://github.com/sympy/sympy/pull/23488#discussion_r907913999

We need to have a specific way to create unevaluated wrapper classes that represent some other expression. Something like

```py
def Unevaluated(Function):
    # subclasses define expression to be the wrapped expression
    @classmethod
    def eval(cls, *args):
        # Evaluate to self.expression on explicit numerical inputs

    def doit(self, deep=True):
        return self.expression

    def _eval_whatever(self):
        return self.expression._eval_whatever()
```

where the last part is basically the same for every possible method that you would want to define. This whole thing can be wrapped up into a single `Function` subclass which you could subclass to specify the expression you want to represent, and only override methods if you don't want the default behavior (like defining a custom code printer).
