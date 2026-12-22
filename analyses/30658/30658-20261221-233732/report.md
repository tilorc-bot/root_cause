Three transformations rewrite each side of a `Relational` as an ordinary expression, and the rewrite takes out a common factor without asking whether the terms can be infinite. `a*x + a*y` can be `oo - oo`, while `a*(x + y)` is then a definite infinity, so the rebuilt relation can have a truth value where the original has none.

Line numbers are for master `3de2294ddc`.

## What goes wrong

Two things combine, and removing either one makes a failing check pass:

1. **The descent.** The function meets a `Relational`, has no rule for it, and rebuilds it from its separately transformed sides.
2. **The rewrite of a side.** `a*x + a*y` becomes `a*(x + y)`. At `a=oo, x=2, y=-1` the first is `nan` and the second is `oo`.

The rewrite happens on plain expressions too. It matters more in a relation because `nan < 1` raises `TypeError`, while `oo < 1` is `False`. The "Simplification contract" at the top of `sympy/core/relational.py` rules out this loss for simplification of a relational, but none of the code below consults it, or any `is_finite` assumption.

The descent is a separate piece of code for each failing check. The rewrite is shared by the first two only.

| Failing check | Descent | Rewrite of the side |
|---|---|---|
| `factor_terms ...` | `factor_terms.do` | `gcd_terms` |
| `together ...` | `together._together` | `gcd_terms` |
| `xthreaded (apart) ...` | `threaded_factory` | `Poly.as_expr()` in `apart` |

## Where

**`factor_terms`**, `sympy/core/exprtools.py:1474`. A `Relational` is not an `Expr`, so it has no `args_cnc` and falls into the generic branch:

```python
        if expr.is_Pow or expr.is_Function or \
                is_iterable or not hasattr(expr, 'args_cnc'):
            args = expr.args
            newargs = tuple([do(i) for i in args])
            ...
            return expr.func(*newargs)
```

Each side that is an `Add` then reaches `gcd_terms` (line 1504).

**`together`**, `sympy/polys/rationaltools.py:84`. The last branch takes every remaining `Basic`:

```python
            else:
                return expr.func(*[ _together(arg) for arg in expr.args ])
```

An `Add` side goes to `gcd_terms` (line 73). This descent is documented: the docstring lists "relational objects" among the things that can be put together.

**`threaded` / `xthreaded`**, `threaded_factory` in `sympy/utilities/decorator.py:44`. Here the descent is explicit:

```python
            elif expr.is_Relational:
                return expr.__class__(
                    func(expr.lhs, *args, **kwargs), func(expr.rhs, *args, **kwargs)
                )
```

`apart` is the only function in SymPy, outside tests, that uses either decorator.

**The factoring in `gcd_terms`**, `_gcd_terms` in `sympy/core/exprtools.py:1195-1200`:

```python
        cont = terms[0]
        for term in terms[1:]:
            cont = cont.gcd(term)

        for i, term in enumerate(terms):
            terms[i] = term.quo(cont)
```

`cont` is `a`, and the quotients `x` and `y` are added on their own. That sum is finite at `x=2, y=-1`.

**The factoring in `apart`**, `sympy/polys/partfrac.py`. The side becomes a polynomial in `a` whose single coefficient is `x + y`. The last line, `return common*(poly.as_expr() + terms)`, writes it back as `a*(x + y)`. `gcd_terms` is not involved.

## How I know

**Disabling one step at a time.** I ran `repro.py` with throwaway patches applied to the clean checkout. "Opaque" means the function returns a `Relational` unchanged. The three controls passed every time.

| Patch | `factor_terms` | `together` | `apart` |
|---|---|---|---|
| none | BUG | BUG | BUG |
| `factor_terms` opaque | OK | BUG | BUG |
| `together` opaque | BUG | OK | BUG |
| `threaded_factory` opaque | BUG | BUG | OK |
| all three opaque | OK | OK | OK |
| `_gcd_terms` takes out no common factor | OK | OK | BUG |

So each check has its own descent, and the first two share the rewrite.

**Tracing.**

- Wrapping `gcd_terms` showed one call from `factor_terms(rel)` and one from `together(rel)`, each turning `a*x + a*y` into `a*(x + y)`, and none from `apart(rel, a)`.
- An `xthreaded` probe function received `a*x + a*y` and then `1`, never the relation.
- Repeating the steps of `apart` gave `Poly((x + y)*a, a, domain='ZZ[x,y]')`, whose `as_expr()` is `a*(x + y)`.

**The side alone.** Without any relation, `factor_terms`, `together`, `gcd_terms` and `apart` all return `a*(x + y)`. At the test point that is `oo`, and the input is `nan`.

**Assumptions make no difference.** `factor_terms` factors the relation in the same way when all symbols are `finite=True`, where it is safe, and when `a` is `infinite=True`.

**`simplify` has a separate path.** `simplify(a*x + a*y < 1)` also gives `a*(x + y) < 1`. It still does with all three functions opaque, and stops when `_gcd_terms` takes out no common factor. `Relational._eval_simplify` does have control, but its first step (`relational.py:672`) simplifies each side as a plain expression:

```python
        r = self.func(*[simplify(a, **kwargs) for a in self.args])
```

No check covers this, because the issue does not report `simplify` as wrong.

## Not checked

- `expand`, `_eval_trigsimp` and `bottom_up`, which the issue names, were not traced to a cause. In a quick run, `expand(a*(x + y) < 1)` changed `False` into a `TypeError` at the same point, and `bottom_up` with `factor_terms` as its callback lost the indeterminacy.
- `factor(rel)` gives the same wrong result. I did not trace its route.
- I did not run SymPy's test suite with the patches. They are experiments, not proposed changes.
- I did not run older releases. From `git log -S`, the relational branch in `threaded_factory` dates from 2010 and the `args_cnc` test in `factor_terms` from 2011.

## Related issues

**Candidate**

- **#31279, item R5 only.** `simplify(Eq(x + 1, 2 + 1/z))` gives `Eq(x, (z + 1)/z)`, which is `False` instead of `True` at `x=1, z=oo`. `_eval_simplify` calls `gcd_terms` on each rebuilt side (`relational.py:862-863`). Replacing those two calls with a plain `Add` cures it, and `together(Eq(x, 1 + 1/z))` makes the same wrong change. The part of `_gcd_terms` at fault differs: R5 comes from the common denominator, this issue from the common factor. R5 stays wrong when only the common factor is disabled.

**Considered and rejected**

- **#31279, item R6.** `expand_mul` distributes a possibly infinite factor over a sum. It breaks the same contract by the opposite rewrite, and it stayed wrong under every patch.
- **#30598.** `reduce_inequalities` separates terms that could give `oo - oo`. The principle is the same, and this issue came out of that area of work, but the code is `_solve_inequality` moving terms across the relation. Its output did not change under any patch.
- **#27881.** `x - x` gives `0` for an infinite `x`. This is evaluation of a plain expression, with no relation involved. Its second example, using `simplify`, did not change under any patch that I tried on it.
- **#30688.** Conditions on denominators in `reduce_inequalities`. It concerns the sign and zero tests for a divisor, not factoring of a side.
- **#26380.** Simplifying a side can make a relation harder to prove. It is about the same first step of `_eval_simplify`, but the result is correct, and all its symbols are positive and so finite.
- **#20584.** `Abs(x) < oo` is evaluated wrongly for a possibly infinite `x`. The cause discussed there is sign deduction in `Add`.
- **#17613.** `factor_terms(oo*I + S.Half)` raised `TypeError`. It is a closed crash on an explicit infinity and does not occur on master.
- **#5031, #19727.** Requests that `Expr` methods and `diff` act on both sides of a relation. They are requests for the descent, not reports of a wrong result.

**What I searched**

- Titles of all SymPy issues, for the function names and for words about relations.
- Text of all SymPy issues and pull requests for `factor_terms`, `together(`, `threaded`, `apart(` and `gcd_terms`. I listed the issues that also mention infinity or `nan` and a relation, and judged most of that list by title.
- The large review issues #30900, #31275, #31279, #31282, #31283, #31286 and #31289, for the same function names only.

I did not search the mpmath tracker or the GitHub discussions, or look systematically for reports that describe this without naming one of those functions. Pull request #30668, "Preserve relational boundaries in algebraic transformations", is probably about this issue, but its file is empty in the tracker copy.
