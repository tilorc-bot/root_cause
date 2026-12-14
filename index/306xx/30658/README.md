# 30658: Algebraic transformations must preserve semantics when applied to Relationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30658](https://github.com/sympy/sympy/issues/30658) |
| **State** | open |
| **Labels** | `core`, `simplify` |
| **Opened** | 2026-10-03 |
| **Updated** | 2026-12-03 |

## Body

`factor_terms` can currently change the truth semantics of a `Relational` by factoring an additive expression whose expanded form may contain an indeterminate sum of infinities.

For example:

```python
from sympy import I, Symbol, factor_terms, oo

a, x, y = map(Symbol, 'axy')

e = a*x + a*y < 1
f = factor_terms(e)

print(e)
# a*x + a*y < 1

print(f)
# a*(x + y) < 1
```

These forms are not equivalent for all values allowed by the assumptions:

```python
reps = {a: oo, x: 2, y: -1}

e.subs(reps)
# raises TypeError because the lhs contains oo - oo

f.subs(reps)
# False
```

The expanded form retains the indeterminacy of

```python
oo*2 + oo*(-1)
```

whereas factoring first gives

```python
oo*(2 - 1)
```

and therefore a definite infinity.

So although

```python
a*x + a*y == a*(x + y)
```

is an ordinary algebraic identity over a field, it is not a semantics-preserving rewrite over SymPy's extended-number expressions when `a`, `x`, and `y` are not known finite.

`factor_terms` already has to avoid algebraic transformations that are invalid in the presence of noncommutative factors. The same principle should apply to transformations that can destroy indeterminacy.

For a relational input, factoring should preserve the truth value for every value allowed by the assumptions. In particular, it should not factor a group if doing so can turn an indeterminate expression into a definite one.

This came up while working on inequality reduction, where applying `factor_terms` after restoring a protected additive group reintroduced the same loss of relational fidelity that the protection was intended to prevent.

### This is a broader transformation/traversal issue

After looking into this further, `factor_terms` appears to be one instance of a more general problem rather than the appropriate place for a special-purpose fix.

Several algebraic transformations currently treat a `Relational` as a transparent container and independently transform its `lhs` and `rhs`. For example, there are routines which recurse using patterns equivalent to

```python
expr.func(*[transform(arg) for arg in expr.args])
```

and the generic `threaded`/`xthreaded` machinery explicitly handles a relational by applying the decorated function independently to its two sides.

Other transformation paths already behave differently. In particular, `simplify` gives `Relational` control through `_eval_simplify`, while `cancel` currently treats a `Relational` as opaque.

So the underlying question seems to be broader:

> When an algebraic transformation reaches an object such as `Relational`, should it be allowed to descend into its arguments without first giving that object an opportunity to control the transformation?

This matters because transforming each side independently is only safe if the transformation preserves the value and definedness of each operand for every value allowed by the assumptions. Ordinary algebraic identities do not necessarily have that property for SymPy's extended-number expressions.

A preliminary survey found at least these categories:

- `simplify`: `Relational` gets control through `_eval_simplify`.
- `expand` and `_eval_trigsimp`: control is already in `Relational`, although the current policy is to transform each side independently.
- `cancel`: treats `Relational` as opaque.
- `factor_terms`, `together`, and some other routines: recursively rebuild an object from transformed arguments.
- `threaded`/`xthreaded`: explicitly transform `lhs` and `rhs` independently.
- generic traversal helpers such as `bottom_up` can also recurse through `Relational` without consulting it.

This suggests that a fix local to `factor_terms` would not address the general problem.

One possible direction would be a transformation protocol analogous in spirit to `_eval_subs`, so that an object can decide whether and how a transformation is allowed to descend into its arguments. Another possibility would be to make semantic containers such as `Relational` opaque to algebraic transformations unless a particular operation explicitly supports them.

I don't think the exact API should be decided in this issue without broader discussion; the important point here is that algebraic transformations which claim to preserve an expression should not silently change the truth semantics of a `Relational`.
