# 29662: sets.ordinals: inconsistency between __eq__ and __hash__

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29662](https://github.com/sympy/sympy/issues/29662) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2026-04-09 |
| **Updated** | 2026-05-03 |

## Body

Related to #14752

In `sets.ordinals`, instances that are equal under == do not have the same hash.
```
>>> from sympy.sets.ordinals import *
>>> a=Ordinal.convert(5)
>>> a==5
True
>>> hash(a)==hash(5)
False
>>> b=OmegaPower(0,5)
>>> b==5
True
>>> hash(b)==hash(5)
False
```
This discrepancy is due to the fancy stuff done in the `__eq__` methods. 

Is this considered a bug in SymPy? If it is, I see three possible fixes of increasing complexity (and in my opinion desirability) of implementation
- Rewrite `_hashable_content` on 'Ordinal' and `OmegaPower'.
- Introduce a subclass of `Ordinal` analogous to `Integer` (call it `FiniteOrdinal`) that handles the fancy stuff, `Ordinal` and `OmegaPower` are changed to use the `__eq__` of `Basic`.
- Inheriting from `Ordinal` is problematic because `Ordinal` serves as both a parent class for ordinals (`OrdinalZero` and `OrdinalOmega`) and as an AST node for addition in Cantor normal form. These two use cases conflict (if it's helpful, I can elaborate on why I see this as a conflict); let's split them into separate classes. Add a new `OrdinalExpr` class that all ordinals inherit from, rename `Ordinal` to `OrdinalAdd`, and make a new `FiniteOrdinal` class that inherits from `OrdinalExpr`. `OrdinalZero` should then inherit from `FiniteOrdinal`, and `OrdinalOmega` should inherit from `OrdinalExpr`.

This last option is my preferred fix, because it most closely matches the inheritance tree of `Expr`, and I think it would be the easiest to maintain going forward if/when new features are added to the module. The proposed changes to the inheritance tree can be made completely backwards compatible using metaclasses with an `__instancecheck__` method if desired and by adding an alias `Ordinal=OrdinalAdd`.
