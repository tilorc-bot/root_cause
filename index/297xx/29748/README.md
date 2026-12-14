# 29748: Typing: Recommend replacing is_Pow, is_Mul, etc with methods that use TypeGuard

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29748](https://github.com/sympy/sympy/issues/29748) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-05-06 |
| **Updated** | 2026-05-06 |

## Body

A single example of what I'm talking about, in the definition of `class Pow` there's the property `is_Pow=true` and then in `solveset` there's `(f.is_Pow and f.base == S.Exp1)` but that leads to a typing error because at `f.base`, `f` doesn't know it's a `Pow`. If it were a method with a typeguard then typing would work properly.

That change would look like, in `class Basic` there'd be a method 

```
def is_Pow(self) -> TypeGuard[Pow]
    return isinstance(self, Pow)
```

and in class Pow the `is_Pow=True` gets removed

of course that has to be done for all the helper properties/classes

This would then mean it'd need to be `(f.is_Pow() and f.base == S.Exp1)` and I'm not sure if that would be considered a breaking change and/or if that is acceptable.

Alternatively to remain backward compatible, `(f.is_Pow and f.base == S.Exp1)` could just be `isinstance(f, Pow) and f.base == S.Exp1)` without messing with the properties (or by explicitly dropping the properties and relying on classes only).


