# 29691: The inheritance tree of the ordinals module is problematic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29691](https://github.com/sympy/sympy/issues/29691) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-14 |
| **Updated** | 2026-04-23 |

## Body

### Description of the issue
Currently, the `sets.ordinals` module consists of four classes. The top-level classes `OmegaPower` and `Ordinal` inherit directly from `Basic` and serve as the building blocks of the Cantor normal form for ordinals, with `OmegaPower` serving as terms, and `Ordinal` serving as an AST node for the addition of these terms. `Ordinal` also serves as a base class for two quasi-singletons, `OrdinalZero` and `OrdinalOmega`. All entries in `OmegaPower` must be `Integer` or `Ordinal`. Thus, `Ordinal` is both an AST node for addition and a base class for all other ordinals. This structure leads to behaviors that make user-defined subclasses problematic of `Ordinal` problematic. For instance, someone might want to introduce Veblen functions or ordinal collapsing functions, and that isn't really possible now.

### All subclasses of `Ordinal` must define their printers
The printers from `Ordinal` are specific to summation, and so anything that subclasses `Ordinal` cannot rely on fallback to the `Basic` printers.

### All subclasses of `Ordinal` with empty args are equal
```
>>> class Foo(Ordinal): pass
... 
>>> Foo()==Ordinal()
True
```
This is closely related to #29662.

### Subclasses can not generally implement all the behavior of `Ordinal`
`Ordinal` has methods that are specifically related to its behavior as an AST node for addition; subclasses that can't be understood as a sum must raise a not implemented exception. This is seen in `leading_term`, where an exception is raised if one tries to access terms on `OrdinalZero()`.
https://github.com/sympy/sympy/blob/f501cb2fe23e074e98e7858e4e6b483959c5ba4f/sympy/sets/ordinals.py#L99-L103
One would run into similar issues if one wanted to define classes for $\varepsilon$-numbers. It's difficult to represent an $\varepsilon$-number as a sum of `OmegaPower`s because $\varepsilon_\alpha = \omega^{\varepsilon_\alpha}$, which makes representation in terms of `OmegaPower` prone to accidental recursion depth errors.

### Any additional behavior added to `Ordinal` has the potential to restrict subclassing and break code
For instance, as mentioned in https://github.com/sympy/sympy/pull/29422#issuecomment-4067126882, it is desirable that `Ordinal()` returns `OrdinalZero()`. Adding this behavior would mean that any subclass of `Ordinal` that expects empty args will need to be careful so that `OrdinalZero()` is not returned upon its construction.

### Suggested mitigation
I suggest splitting the behaviors of `Ordinal` into two separate classes, and `OrdinalExpr` class that serves as the superclass of all ordinals and is designed for subclassing, while the `Ordinal` (possibly renamed to `OrdinalAdd`?) continues to serve as the AST node for addition. `OmegaPower` should then be reworked to accept `OrdinalExpr` as arguments. (Probably `OmegaPower` can also subclass from `OrdinalExpr`?)
