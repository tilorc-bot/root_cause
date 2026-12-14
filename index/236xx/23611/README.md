# 23611: Add inverse_set() method to generalize inverse()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23611](https://github.com/sympy/sympy/issues/23611) |
| **State** | open |
| **Labels** | `functions`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2022-06-09 |
| **Updated** | 2022-06-10 |

## Body

Right now, classes can define an `inverse` method to return an inverse function. This tells `solve` and `solveset` how to invert the function. It works like

```py
class asin(Function):
    def inverse(self, argindex=1):
        return sin
```

The problem is that because it returns a single function object, it only really works for one-to-one functions (left inverse). Functions that are multivalued can't return a single inverse function. Some multivalued functions have inverse defined anyway (like `exp`) and some do not (like `sin`). 

I propose generalizing this with a new method `inverse_set`. It would look like

```py
class sin(Function):
    def inverse_set(self, symbol, argindex=1):
        n = Dummy('n', integer=True)
        return ImageSet(Lambda(n, (-1)**n*asin(symbol) + n*pi), Integers)
```

(see https://en.wikipedia.org/wiki/Inverse_trigonometric_functions#Solutions_to_elementary_trigonometric_equations).

`solveset` would then use this to solve expressions containing `sin` (for known functions like `sin`, it may also use other algorithms and rewrites in addition to this). For instance, `solveset(sin(x) - y, x)` would be equivalent to `sin(x).inverse(y)` (n.b. solveset currently can't handle this equation). We could also define a general `inverse_set` on the `Function` base class that returns a ConditionSet, although it might only be convenient for end-users of the method. 

For `solve` to make use of `inverse_set`, we would need to implement more general translation from `solveset` to `solve`, which needs to be done anyway.

Note that `inverse_set` would primarily only be defined on `Function` subclasses. The logic in `solveset` would still be needed to invert the functions inside of larger expressions. 

It may make more sense for it to be method that starts with an underscore, like `_eval_inverse_set`, so that users aren't encouraged to use it directly. Although this is a much more end-user friendly API since it would return an actual expression rather than a callable function. 
