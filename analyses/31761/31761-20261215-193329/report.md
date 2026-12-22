# Issue 31761 — Product substitution loses the boundary between two powers

All eight failures arise in `Mul._eval_subs` in `sympy/core/mul.py` at
`3de2294ddce790c550e4439ec7a61b4a0c094bfd`. The product matcher loses
the distinction between an exponent on the base of a square root and
an exponent belonging to a single power. When it rebuilds an unmatched
factor, it multiplies the inner exponent by the outer one. This changes
the principal value even when the substitution leaves the radicand alone.

## Where the distinction is lost

The local helper `breakup` processes each factor as follows (1758–1765).

```python
a = powdenest(a)
(b, e) = base_exp(a)
if e is not S.One:
    (co, _) = e.as_coeff_mul()
    b = Pow(b, e/co)
    e = co
if a.is_commutative:
    c[b] += e
```

For `sqrt(z**2)`, both `e` and `co` are `1/2`. Thus `Pow(b, e/co)`
is `Pow(z**2, 1)`, which evaluates to `z**2`. Nothing in the dictionary
records that the exponent left over after division was 1. In particular,
two distinct inputs produce exactly the same entry.

| Factor | Initial base | Initial exponent | Dictionary entry |
| --- | --- | --- | --- |
| `sqrt(z**a)` | `z**a` | `1/2` | `z**a: 1/2` |
| `z**(a/2)` | `z` | `a/2` | `z**a: 1/2` |

Lines 1820–1821 call `breakup` on the expression and the pattern. For
`x*y`, the pattern dictionary is `{x: 1, y: 1}`. After matching both
symbols once, the loop over `c` takes this branch for the remaining
key (1974–1975).

```python
else:
    margs.append(rejoin(b.subs(old, new), c[b]))
```

In `rejoin` (1777–1778) the key is split again.

```python
(b, e) = base_exp(b)
return Pow(b, e*co)
```

For a power, `base_exp` calls `a.as_base_exp()` (1745–1746). Applied to
`z**2`, this retrieves 2 from the radicand. The call is now `Pow(z, 1)`.
The square root is already gone before the final multiplication at 1983.
For unrestricted `z`, taking the principal square root after squaring can
change the sign, as `sqrt((-2)**2) = 2` demonstrates.

## Experiments

I ran the recorded checks against the clean tree, then used Python's
`sys.settrace` with `SYMPY_USE_CACHE=no` to inspect the factors, both
dictionaries, the arguments and return value of `rejoin`, and `margs`.
Every failing check passed through line 1975 with coefficient `1/2`.

| Checks | Key after recursive substitution | Return from `rejoin` and consequence |
| --- | --- | --- |
| `unrelated square root`, `negative z`, `negative imaginary z`, `nonunit replacement` | `z**2` | `z`, giving `-2` or `-I` where the principal values are `2` or `I`. Replacing by 2 gives final factors `[2, 1, 1, z]`. |
| `product inside and outside root`, `negative inner sum` | `(z + 1)**2` | The inner substitution succeeded. Then `rejoin` returned `z + 1`, giving `-1` at `z = -2`. |
| `square root of a cube` | `z**3` | `z**(3/2)`, giving `-I` at `-1` although the radicand is `-1` and its principal root is `I`. |
| `square root of a symbolic power` | `z**a` | `z**(a/2)`, identical to the passing single-power control. |

I evaluated the two factors in the first table at `a = 2`, then `z = -2`.
They gave 2 and −2 respectively. After multiplying each by `x*y` and
substituting `x*y = 1` first, both gave −2. The other controls also fit
the trace. Setting `z = -2` first leaves the factor 2. Replacing only
`x` bypasses product matching at 1730–1731. For `sqrt(z**2 + 1)` the key
is a sum, so `base_exp` returns the entire sum with exponent 1.

I made two independent changes in memory to isolate the failure. Skipping
`powdenest` at 1758 left the same eight failures. In a separate run I let
line 1975 compute its result, then substituted the independently expected
factor in `margs` for just the four nested roots in the table, selected by
their original factors. All 12 checks passed with the rest of the product
assembly and later numeric substitutions unchanged. I did not test
noncommutative roots, partially matched roots or arbitrary branch conditions.

## Related issues

I found no other issue with evidence of this same failure. I searched SymPy
issue titles, bodies and comments for substitution and power terminology,
`Mul._eval_subs`, `breakup`, `rejoin`, nested roots, product patterns in
`.subs(...)` and references to #31761 and PR #31792. I followed the links
through PRs #31762 and #31792. The cube example in #31762 reproduces above.

### Candidates checked on master

- **#31794** appears alongside this issue in PR #31792. With `u = x*y`,
  I traced `(u/z).subs(u, 2*u)`. At 1795 the numerator substitution already
  gives `2*x*y/z`. The matcher then finds `x*y` again and produces
  `4*x*y/z`. The sign, reciprocal and leftover-`y` examples also match
  twice. None loses a nested exponent.
- **#5651** concerns a missed denominator match. `(1/(x*y)).subs(x*y, 2)`
  gave `1/2` during fraction handling, before the unmatched-factor loop.
- **#5138**, examples 2 and 3, reported missed matches. I got
  `4*y**(x/2)` and `2*exp(x)`. Here line 1973 rebuilds a matched factor's
  remainder. The rational coefficient came from the same exponent.
- **#6923** also lost a square root. The negative trigonometric product
  now gives `-sqrt(2)*sin(2*a)`. The trace shows `rejoin(2, 1/2)` at
  1973. Commit `5814c58c35` documents the overwritten entry for base 2
  during coefficient extraction. There is no inner power.
- **#1451 and #6441** report the same coefficient error. I got `y**2`
  for `(4*x**2).subs(2*x, y)`. Both factors are consumed. **#6361 and
  #6421** concern coefficient handling when `I` shares a base with `-1`
  (commits `65492eb8a2` and `d27debf6b0`). Their reduced substitutions
  `(-I*x).subs(-x, 2)` and `(-2*I).subs(2*I, t)` gave `2*I` and `-t`.
- **#5180** matches a power directly. `(x**3).subs(x**2, y)` stayed
  `x**3`. **#4526 and #4533** substitute symbols into radicals and gave
  `2` and `-3*sqrt(3)*I`. **#6199** substitutes a symbol into a nested
  power and separately calls `powdenest`, which preserved the nesting
  in my run. None invokes product reconstruction.
- **#4946 and #6096** concern exponent regrouping in `powsimp` and
  `collect`. I got `(-1)**(2*x)` and `y**(2*x)*(a + b)` respectively.
  **#29684** reproduced as `refine(sqrt(x**3), Q.real(x))` returning
  `Abs(x)**(3/2)`. **#30976** concerns sign inference, with the square
  root already represented by `Abs` before substituting `n = 1` in my
  run. **#31286 S7** reproduced with `solve` returning `[]` by default
  and `[2]` with `force=False`. These examples never reached `rejoin`.

### Other leads and limits

I excluded #3449 (power construction), #11584 (requested simplification),
#12576 and #13004 (matching noncommutative powers directly), and #22529
(matching a power under assumptions) from their examples. #4764 reports
an unbound local variable. The references in #5542 to the matcher quote
the history of #5138, with no demonstration of this exponent loss after
unpickling. #31275 V67 concerns a test assertion, and the power examples
in #31283 concern simplification routines.

I did not rerun historical releases, search mpmath or discussions, or
systematically trace callers that use substitution internally. Reports
without a recognizable expression or substitution terminology may be missing.
