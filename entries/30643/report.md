`infinitesimals()` and `checkinfsol()` each solve the ODE for `y'` and keep only the first root, `h = sol[0]`. Everything after that is done for `y' = h`, so for an ODE with several roots both functions answer for one branch, and nothing in the result says so.

## What goes wrong

The issue's equation is `y*y'**2 - (y - x)*y' - x = (x + y*y')*(y' - 1)`. It is not linear in `y'`, so the match against `a*df + b` fails and both functions fall back to `solve(eq, df)`, which returns `[1, -x/y(x)]`. Both keep `1` and drop `-x/y(x)`.

A symmetry of the whole equation must satisfy the determining equation

    eta_x + (eta_y - xi_x)*h - xi_y*h**2 - xi*h_x - eta*h_y = 0

for every root `h`. For `(xi, eta) = (0, 1)` the left side is 0 for `h = 1` and `-x/y**2` for `h = -x/y`. The second value is never computed.

`checkinfsol` does not catch the wrong generator because it makes the same choice independently: the same `solve` call on the same equation, then the same `sol[0]`. It therefore tests the generator on the branch it was derived from.

## Where

`sympy/solvers/ode/lie_group.py`, `infinitesimals`, lines 253-258:

```python
sol = solve(eq, df)
...
h = sol[0]  # Find infinitesimals for one solution
```

`h`, its derivatives and `1/h` are all the heuristics receive (`match = {'h': h, 'func': func, 'hx': hx, 'hy': hy, 'y': y, 'hinv': hinv}`), so no heuristic can see the other roots.

`sympy/solvers/ode/ode.py`, `checkinfsol`, lines 2951-2956, has the same two statements and the same comment. The determining equation is then built once, from that `h`:

```python
pde = (eta.diff(x) + (eta.diff(y) - xi.diff(x))*h -
    (xi.diff(y))*h**2 - xi*(h.diff(x)) - eta*(h.diff(y)))
```

These are two copies of one mistake, and each failing check belongs to one copy:

| Check | Copy |
|---|---|
| `infinitesimals returns symmetries of the equation` | `lie_group.py` |
| `checkinfsol rejects the translation in y` | `ode.py` |

The code comment shows that using one root was deliberate. The docstrings do not mention it. Both copies were added in `4a4aaa594a` (July 2013).

## How I know

All runs were on `3de2294ddc` with the issue's equation. "Residuals" are the determining equation evaluated by my own code on the roots `(1, -x/y)`.

1. **Recording `solve`.** Both functions call it with the whole equation and get `[1, -x/y(x)]`.

2. **Reversing the order of the roots** that `solve` returns for this equation, in one function at a time:

   | Reversed in | `infinitesimals` returns | Residuals | `checkinfsol` on `(0, 1)` |
   |---|---|---|---|
   | neither | `(0, 1)` | `0, -x/y**2` | `(True, 0)` |
   | `infinitesimals` only | `(0, 1/y)` | `-1/y**2, 0` | `(True, 0)` |
   | `checkinfsol` only | `(0, 1)` | `0, -x/y**2` | `(False, -x/y**2)` |
   | both | `(0, 1/y)` | `-1/y**2, 0` | `(False, -x/y**2)` |

   Each function's answer follows its own `sol[0]` and not the other's. The other root is no better for `infinitesimals`: it gives a generator that fails on `y' = 1`. With both reversed, `checkinfsol` confirms that wrong generator too, so the agreement comes from the shared choice.

3. **Giving each branch as its own ODE.** For `y' = 1` and `y' = -x/y`, `infinitesimals` returns `(0, 1)` and `(0, 1/y)`, each correct for its ODE. `checkinfsol` on `(0, 1)` gives True and False. The heuristics used here and the determining equation in `checkinfsol` are therefore right for a given `h`; the error is in the choice of `h`. The true symmetry `(x, y)` passes on both branches.

4. **Other equations with several roots.**

   | Equation | Returned | Residuals per root | `checkinfsol` |
   |---|---|---|---|
   | `(y' - y)*(y' + y)` | `(0, exp(-x))` | `0, -2*exp(-x)` | True |
   | `y'*(y' - y)` | `(0, 1)` | `0, -1` | True |
   | `(y' - x)*(y' - y)` | `(0, 1)` | `0, -1` | True |
   | `y'**2 - y` | `(0, sqrt(y))` | `0, 0` | not run |
   | `y'**2 - x*y' - y` | `(x/2, y)` | `0, 0` | not run |
   | `y*y'**2 - x` | `(0, 1/sqrt(y))` | `0, 0` | not run |

   Several roots do not always give a wrong answer. In the last three the roots are conjugate, and the generator found for one also holds for the other. In the wrong cases the roots are unrelated.

`hint='all'` is affected in the same way: on the issue's equation it also returns `(1, 0)`, with residuals `0, 1/y`.

`dsolve(..., hint='lie_group')` is not affected on the equations where I ran it (the issue's and the first three in the table). `LieGroup._get_general_solution` in `single.py` loops over all roots of `solve(eq, df)` and passes each branch on as `Eq(df, s)`, so a symmetry of one branch is what it needs.

## Not checked

- The issue's count for Kamke's equations (22 of 23), and what causes the one disagreement that is not of degree 2 or more. The equations are not listed.
- Equations for which `solve` returns an incomplete list of roots, or `RootOf` objects.
- Older releases. The 2013 date comes from the git history, not from running old versions.
- The heuristics in general. Experiment 3 covers only those that produced results here, and #31286 (Y2) reports a separate defect in one of them.

## Related issues

Listed in `cause.json`:

- **#10043** (closed): `dsolve` lost solutions of equations that factor. In part this was a third copy of the same choice, `h = sol[0].subs(func, y)` in `ode_lie_group`, added in `b59929491e`. A contributor's comment there (3 August 2019) names both `lie_group` and `infinitesimal` as using "only one solution". `dsolve` was changed to loop over the roots (`64a273048b`; PR #17527), while the copies in `infinitesimals` and `checkinfsol` stayed. The symptom differs, so it is not a duplicate.

Considered and rejected:

- **#31286**, item Y2: `infinitesimals` returns non-symmetries from the `function_sum` heuristic. I ran its first example. The ODE is linear in `y'` with a single root, and `checkinfsol` correctly returns False. The cause is in the heuristic, and the item itself calls #30643 a different defect.
- **#30644**: crashes (`TypeError`, `KeyError`, `UnboundLocalError`) inside the heuristics, not wrong generators. Two of its three examples are linear in `y'`.
- **#14760**, **#15219**, **#17865**: `IndexError` from `sol[0]` on an empty list. No root is dropped. For #14760's equation the generator now returned holds on both roots.
- **#17322**: hangs, `separatevars` failures and the same `IndexError` in the `lie_group` solver.
- **#16387**, **#25773**: a hang and an `IndexError` in later steps of the `lie_group` solver.
- **#2372** (closed): `infinitesimals` gave different output on a second call because of the cache and a `Dummy`. The ODE is linear in `y'`.

How I searched: a text search of all SymPy issues and pull requests for `infinitesimals`, `checkinfsol`, `lie_group`, Lie or point symmetries and determining equations, then of the items mentioning `dsolve` or ODEs for wording about missing solutions or a single root or branch. I read the matching passages of the likely ones, not every thread, and judged the rest by title. I did not search mpmath's tracker, the GitHub discussions, or for `sol[0]`-style root choices outside the ODE code.
