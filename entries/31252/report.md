`deltasummation` tests only the forward interval when the order of the bounds is unknown, so it loses the negative contribution from a reversed sum.

## Where the contribution disappears

For integer bounds `a, b` and a delta equal to one at `i = j`, the sum is 1 if
`a <= j <= b`, −1 if `b < j < a`, and 0 otherwise. The second case follows
from the Karr convention in the `Sum` docstring. Reversing the sum negates
the terms strictly between the endpoints.

In `sympy/concrete/summations.py`, `Sum.doit` handles a reversal it can
prove before dispatching to `eval_sum` (lines 279–287).

```python
dif = b - a
if dif == -1:
    # Any summation over an empty set is zero
    return S.Zero
if dif.is_integer and dif.is_negative:
    a, b = b + 1, a - 1
    f = -f

newf = eval_sum(f, (i, a, b))
```

When the sign is unknown, the original limits reach `eval_sum`. Its
comparison at line 1088 also requires comparable bounds. For the simple
delta it returns immediately (lines 1109–1110).

```python
if _has_simple_delta(f, limits[0]):
    return deltasummation(f, limits)
```

In `sympy/concrete/delta.py`, `deltasummation` first tests the sign again
(lines 293–294).

```python
if ((limit[2] - limit[1]) < 0) == True:
    return S.Zero
```

Neither symbolic input takes that return. After extracting the delta and
solving for the index, the function reaches lines 322–328.

```python
value = solns[0]
if no_piecewise:
    return expr.subs(x, value)
return Piecewise(
    (expr.subs(x, value), Interval(*limit[1:3]).as_relational(value)),
    (S.Zero, True)
)
```

The interval condition expresses only `a <= value <= b`. Its fallback
assigns zero to every other case, including `b < value < a`. For the
reported sum the condition includes `2 <= 1`. For the lower-bound variant
it includes `1 <= 0`. Both are false independently of `n`, so the
`Piecewise` collapses to the constant zero.

## Experiments on master

I used the clean tree at `3de2294ddc` with integer symbols and traced calls,
line numbers, locals and returns with `sys.settrace`.

- For `Sum(KroneckerDelta(i, 1), (i, 2, n)).doit()`, the difference was
  `n - 2` and its `is_negative` was `None`. For limits `(i, n, 0)` the
  difference was `-n` with the same unknown sign. Both calls reached line
  325 with `solns = [1]`, `expr = 1` and `no_piecewise = False`. Evaluating
  the interval test on those locals gave `False`. Both calls returned
  zero there. Calling `deltasummation` directly with the same inputs also
  gave zero. This accounts for all four failing checks, including the
  missing free symbol, upper bounds 0 and −1, and lower bound 2.
- Substituting `n = 0` first gave a difference of −2. I saw `Sum.doit`
  pass a negated delta and bounds 1, 1 to `eval_sum`. Its singleton branch
  (lines 1086–1087, `if a == b: return f.subs(i, a)`) returned −1 without
  calling `deltasummation`.
- Leaving the delta point `j` symbolic exposed the condition before it
  collapsed. With limits `(i, 2, n)` I got
  `Piecewise((1, (j >= 2) & (j <= n)), (0, True))`. Substituting
  `j = 1, n = 0` gave zero. Setting the point to 2 instead gave
  `Piecewise((1, n >= 2), (0, True))`, consistent with the endpoint checks.
- I varied `a, b, j` independently from −2 through 2 and compared both
  evaluation orders with `int(a <= j <= b) - int(b < j < a)`. I ran all
  125 triples once with a symbolic upper bound and once with a symbolic
  lower bound. In each run, evaluating first gave zero for all 10 expected
  negative values and got all 80 zeros and 35 positive values right.
  Substituting first passed all 125 comparisons in each run.

I did not test both bounds symbolic at once, explicit `delta_range` values
for this bug, or earlier releases.

## Related issues

I searched open and closed SymPy and mpmath issue text, including comments,
for Kronecker delta spellings, delta summation helpers, Karr, empty sums and
reversed limits. I also searched SymPy for `KD(`, `deltaproduct`,
`concrete/delta` and references to #31252.

### Shared cause in #7086

The first member comment in #7086 raises the reversed case for the first
two products of `(x + y)*(y + KroneckerDelta(i, j))`. I traced
`deltaproduct` with integer indices and captured the summand, limits and
return value of its call to `deltasummation` at `delta.py:201–207`.
Both calls reached line 325 with `no_piecewise=False`. With `x = y = 1`
I obtained the following results.

| Product limits | Substitutions | Inner condition | Inner result after substitution | Product result |
| --- | --- | --- | --- | --- |
| `(j, 1, k)` | `k = -1, i = 0` | `1 <= i <= k` | 0 | 1/2 |
| `(j, k, 3)` | `k = 5, i = 4` | `k <= i <= 3` | 0 | 1/2 |

Replaying each captured call as a `Sum` gave zero when evaluated first
and −1/2 when specialized first. Each reversed sum has one interior
term of weight 1/2. This is the same lost contribution as in #31252.

The product also has a separate constraint. Each concrete reversed
`Product` gave 1/4, the reciprocal of the sole interior factor 4.
The expansion's base term 1/2 plus the correct inner sum −1/2 would
give zero. This is why the two issues only partly share a cause.
The original forward singleton complaints in #7086 concerned a missing
range check altogether (see commit `11e3691402`). The third, pure delta
product bypassed `deltasummation` in my trace.

### Candidates excluded

- **#31288 G2 and #31275 V47** also reached line 325. For
  `KroneckerDelta(2*k, j)` over 0 through 3 with `j = 1`, and
  `KroneckerDelta(x, y)` over all integers with `y = 1/2`, I got 1 in
  each case after substitution. The interval admits the noninteger
  root 1/2. Both ranges are forward. **#31288 G1** took line 324 with
  `no_piecewise=True` for the outer delta, giving 2 for the singleton
  product at `n = 1, j = m = 5`. **#31288 P2** concerns the fallback
  when evaluation fails, whereas here evaluation returns a value.
- **#27359** exposed the bound index in `x[i] > 0` when I ran
  `piecewise_fold` with the sum still unevaluated. **#12418** likewise
  concerns moving an index-dependent condition outside a nested sum.
- **#12750 and #12751** concern unevaluated sums. Calling `doit()` on the
  sum and the indexed derivative gave `Piecewise((1, n >= 1), (0, True))`
  for both. The delta lies at the lower endpoint and cannot be strictly
  inside a reversed interval.
- **#6580** requests forward delta summation, which returned 1 for a
  positive integer point over 1 to infinity. **#7023** asks for partial
  evaluation of nested infinite sums. **#17224** discusses substitution
  of infinity and finiteness assumptions. **#20872** (the #20031
  probability example) has two fixed forward ranges from 1 to infinity.
- **#2597** reports recursion in an outer sum over a positive range.
  **#11030 and #11054** concern the cost of folding piecewise expressions.
  **#12300** uses positive matrix dimensions and gave the correct total
  `N` for `Identity(N)`. In **#30900 E3-1** the permutation matrix entry
  was already zero before summing.
- **#6274 and #6582** use ordinary polynomial sums with concrete limits.
  I got −10 and −2 for the respective sums from 5 to 0 and 3 to 1.
  **#28289, #28746 and #29849** discuss the convention or its documentation.
  **#27893 and #31275 V46** concern infinite reversed limits without
  deltas. **#30593** loses a binomial sum's singleton value at zero
  without entering the delta branch.

I did not search pull request conversations, discussions or external links,
or reproduce every historical example. The text search can miss reports
where a delta arises indirectly and the intermediate expression is absent.
