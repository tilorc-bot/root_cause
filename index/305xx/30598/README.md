# 30598: `reduce_inequalities` can lose required finiteness conditions when rearranging nonfinite terms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30598](https://github.com/sympy/sympy/issues/30598) |
| **State** | open |
| **Labels** | `solvers.inequalities` |
| **Opened** | 2026-09-27 |
| **Updated** | 2026-09-27 |

## Body

Consider:

```python
from sympy import reduce_inequalities, symbols

x, y, z = symbols('x y z')
a, b, c = symbols('a b c', real=True)

ineq = a*(-y - 2*z + 1) < b - 2*c - x
reduce_inequalities([ineq], y)
```

Currently this gives

```python
-a*y < 2*a*z - a + b - 2*c - x
```

The transformation has moved the `z`-dependent term out of the additive group containing `y`. Since `z` is not known finite, this is not unconditionally equivalent for extended-real values: the original expression can contain an indeterminate sum such as `oo - oo`, while the rearranged expression separates those terms.

An unconditional reduction can move the known-finite terms `a`, `b`, and `c`, while keeping the potentially nonfinite `y` and `z` dependence together:

```python
a*(y + 2*z) > a - b + 2*c + x
```

To continue from there to

```python
-a*y < 2*a*z - a + b - 2*c - x
```

requires the additional condition that `z` is finite.

There is a similar distinction when fully solving for `y`: after making the non-target members of the protected additive group finite, division by the coefficient of `y` also requires the usual nonzero/sign conditions. For an inequality, an unknown sign requires branching rather than unconditional division.

The relevant code in `_solve_inequality` currently forms

```python
expr = ie.lhs - ie.rhs
```

and later uses

```python
b, ax = e.as_independent(s, as_Add=True)
e -= b
rhs -= b
```

to move all terms independent of the target symbol. Independence from the target is not sufficient here: a term can be independent of the target while still being a potentially nonfinite member of the same additive group. Moving such a term can remove a possible `oo - oo` indeterminacy.

A useful rule seems to be:

> When reducing a relational, potentially nonfinite additive terms that can contribute oppositely directed infinities must remain in the same additive group. Known-finite terms may be rearranged freely. Splitting such a group is valid only under finiteness conditions on the terms being removed.

`_solve_inequality` already accumulates conditions for operations such as removing denominators. It may need to similarly retain finiteness conditions introduced when isolating the target symbol.

The unconditional result for the example above should therefore preserve the `y + 2*z` group rather than moving `z` across the relation.

