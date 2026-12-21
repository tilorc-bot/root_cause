# Symbolic delta sums lose the negative contribution

All five failures have one cause. When the order of the bounds is unknown, `deltasummation` evaluates a simple Kronecker delta using only membership in the forward interval. Its result is already wrong before substitution.

For integer bounds `a, b` and a delta equal to one at `i = p`, the sum is 1 if `a <= p <= b`, **−1 if `b < p < a`**, and 0 otherwise. The second case follows from the Karr convention in the `Sum` docstring (`sympy/concrete/summations.py`, lines 98–103). Reversing the bounds negates the sum and excludes both endpoints.

## Where the case disappears

Line numbers refer to `3de2294ddc`. In `sympy/concrete/summations.py`, `Sum.doit` handles a known reversal before summation (279–287).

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

With unrestricted integer bounds the sign can be unknown. In that case `eval_sum` receives the original limits. Its separate comparison at line 1088 requires comparable endpoints. For these symbolic inputs it reaches lines 1109–1110 instead.

```python
if _has_simple_delta(f, limits[0]):
    return deltasummation(f, limits)
```

In `sympy/concrete/delta.py`, `deltasummation` has an early return at lines 293–294.

```python
if ((limit[2] - limit[1]) < 0) == True:
    return S.Zero
```

None of the five failures takes this branch. The inequality is undecided. The helper extracts the delta, solves for the index at line 317 and reaches lines 322–328.

```python
value = solns[0]
if no_piecewise:
    return expr.subs(x, value)
return Piecewise(
    (expr.subs(x, value), Interval(*limit[1:3]).as_relational(value)),
    (S.Zero, True)
)
```

Here `value` is the correct index `p`, `expr` is 1 and `no_piecewise` is false. The interval test expresses exactly `a <= p <= b`. The zero default combines a genuine miss with every reversed interval, including those containing `p` strictly inside.

## Evidence on master

I cleared SymPy's cache between cases and used `sys.settrace` to inspect the sign test, helper locals and return values for both evaluation orders. In each failing symbolic call, `dif.is_integer` was true and `dif.is_negative` was `None`. The table shows the condition at line 326 and the value returned by `deltasummation`.

| Failing check | (a, b, p) | Condition | Symbolic result |
| --- | --- | --- | --- |
| doit then substitute n=0 | (2, n, 1) | False | 0 |
| longer reversed sum n=-2 | (2, n, 1) | False | 0 |
| reversed sum includes 0 at n=-1 | (2, n, 0) | False | 0 |
| symbolic lower bound | (m, 0, 1) | False | 0 |
| both bounds symbolic reversed | (m, n, 1) | m ≤ 1 and n ≥ 1 | 1 if true, 0 otherwise |

For the last row the result remains a `Piecewise`. It gives 0 at `(m, n) = (2, 0)` and 1 at `(0, 2)`. Thus the failure persists even when the condition survives simplification.

Substituting first gave −1 in all five cases. For bounds 2 and 0 the trace showed `eval_sum` receiving the negated delta over 1 through 1. Its singleton shortcut (1086–1087) returned −1. For bounds 2 and −2 the negated delta reached `deltasummation` over −1 through 1, where the interval test succeeded. I also replaced `n` by `1-r` for a positive integer symbol `r`. This made the sign known while keeping the bound symbolic. Substituting before `doit()` gave −1 and substituting afterwards gave 0.

I checked all 343 triples `(a, b, p)` in −3 through 3 against Python sums of `j == p` over `range(a, b+1)` for forward bounds and negated sums over `range(b+1, a)` otherwise. Concrete evaluation agreed throughout. Evaluating with two symbolic bounds first agreed on all 224 zeros and 84 ones and returned zero for all 35 negative ones.

I did not establish the behavior for general weighted or multiple deltas, infinite or noninteger bounds, or trace older releases.

## Related issues

I searched issue titles, bodies and comments in both tracker copies for Kronecker delta spellings, `KD(`, `deltasummation`, Karr, reversed bounds or limits, and references to #31252 and its associated pull requests. I found one shared example and no duplicate report.

**#17224, comment 515191494.** The comment displays a symbolic result for unrestricted `M`. With plain symbols I ran

```python
s = Sum(KroneckerDelta(m, n), (m, -M, M))
t = s.doit()
t.subs({M: -1, n: 0})  # 0
s.subs({M: -1, n: 0}).doit()  # -1
```

The trace showed `deltasummation` returning the displayed forward-only condition `(M >= n) & (M >= -n)` with a zero default. At these values the sole interior index is 0. I chose this finite substitution to test the formula. The comment discusses taking `M` to infinity, and that question is outside the link.

I excluded the following candidates.

- **#31275 V47 and #31288 G2.** I reproduced 1 for a delta at `1/2` on the full integer line and for `KroneckerDelta(2*k, j)` over 0 through 3 at `j = 1`. The same interval test admits a noninteger root in forward bounds. All five roots here are integers. #31275 V46 concerns reversed infinite limits. #31288 G1 suppresses the range condition in a product, and P2 concerns retaining the original limits after evaluation fails.
- **#12750 and #12751.** Both examples gave me the delta sum from 1 to `N` with support at 1. Its evaluated condition `N >= 1` is sufficient because a reversed sum excludes 1. The reports concern unevaluated sums after simplification or differentiation.
- **#7086.** The mixed product examples report errors at singleton bounds. I traced the reversed pure-delta product separately. It bypasses `deltasummation`. #6581 also concerns products, with fixed forward limits.
- **#2597, #12300, #12418 and #27359.** These concern recursion in an outer sum, a positive-size identity matrix, nested `Piecewise` construction and a free index introduced by folding, respectively. For #12300 I evaluated the identity sum and observed `no_piecewise=True` and the correct total `N`.
- **#6580, #7023 and #20872.** Their delta examples have fixed forward limits from 1 to infinity. #11030 reports a slowdown.
- **#6274, #27893 and #28289.** These concern numeric evaluation of an empty sum, infinite bounds and the reversal convention itself. #28746 and #29849 concern documentation. None requires delta evaluation. #30593 loses a singleton in a binomial sum with nonnegative bounds.

I screened search hits for relevant examples and did not run every historical report. I did not search discussions, linked external material or examples that produce deltas implicitly without matching the search terms. #31261 and #31394 are pull requests.
