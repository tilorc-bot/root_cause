Both `reported float 0.5` and `float 0.25` time out because SymPy's `hyperexpand` keeps incrementing an exact integer until it compares structurally equal to a `Float`. The counter reaches the target's numerical value, passes it and continues in the same direction. Each iteration appends another shift operator to a list.

## Where the loop loses its stopping condition

In `sympy/simplify/hyperexpand.py`, `_hyperexpand` calls `devise_plan(func, formula.func, z0)` at line 2054 to turn a known hypergeometric formula into the requested one. The nested `do_shifts` chooses the direction once per parameter (lines 1571–1583).

```python
    def do_shifts(fro, to, inc, dec):
        ops = []
        for i in range(len(fro)):
            if to[i] - fro[i] > 0:
                sh = inc
                ch = 1
            else:
                sh = dec
                ch = -1

            while to[i] != fro[i]:
                ops += [sh(fro, i)]
                fro[i] += ch
```

Here `devise_plan` takes the upward branch at lines 1641–1644, shifting the lower hypergeometric parameter first via `do_shifts_b`. It starts at `Integer(2)`. Adding `1` preserves the integer type. The test uses SymPy's structural equality (`Float.__ne__` and `Float.__eq__` in `sympy/core/numbers.py:1119–1129`, then `Basic.__eq__` in `sympy/core/basic.py:552–554`). I checked that `Float(3) - Integer(3)` is zero while `Float(3) != Integer(3)` is true, and likewise for 5. Both targets are exactly representable. No integer in this progression can satisfy the exit condition.

## How the integrals reach the loop

I ran the five checks on clean master `3de2294ddc` and repeated the calls with `sys.settrace` to record the parameters and stop after 12 shifts in any one call to `do_shifts`. Both timeouts occurred inside `integrate`, before checking the derivative.

`Integral._eval_integral` calls `meijerint_indefinite` at `sympy/integrals/integrals.py:1342`. In `sympy/integrals/meijerint.py`, I observed `c = 0` and `b` equal to the input exponent in `_meijerint_indefinite_1`. The relevant lines are 1710, 1728–1729 and 1736.

```python
        rho = (c + 1)/b
        # ...
            r = meijerg(
                list(g.an) + [1-rho], list(g.aother), list(g.bm), list(g.bother) + [-rho], t)
        # ...
        r = hyperexpand(r.subs(t, a*x**b), place=place)
```

The reciprocals `rho` were SymPy floats `2.0` and `4.0`. In `hyperexpand.py:2294–2303`, `_meijergexpand.do_slater` formed the following targets. Both used the exact origin `Hyper_Function((1, 1), (2,))`. I recorded the lower parameter at the loop test on line 1581.

| Exponent | Target upper and lower parameters | Counter when the difference reached zero | Next counter | After 12 shifts |
|---|---|---|---|---|
| `0.5` | `(1, 2.0), (3.0,)` | 3 | 4 | 14 |
| `0.25` | `(1, 4.0), (5.0,)` | 5 | 6 | 14 |

The exact quarter used the same origin and stopped shifting the lower parameter at `Integer(5)`. The exact half returned without entering `devise_plan`. For `0.75`, the origin and target already matched in both plans, so neither required shifts.

I also ran `hyperexpand(hyper([1, u], [u+1], z))` for symbolic `z`. The same loop ran past the target for `u = 2.0` and `4.0`, while `2` and `4` gave logarithmic expressions. To isolate the comparison, I called `devise_plan` directly with the same origin and varied one target parameter at a time. With only the lower parameter floating, the lower shift overshot. With only the second upper parameter floating, the lower shift finished and `do_shifts_a` overshot instead. The all-integer plans returned two and six operators respectively.

I did not test other precisions, classify all exponents or measure resource exhaustion.

## Related issues

I found no other issue with evidence of the same loop failure. I searched the SymPy tracker titles, bodies and comments for `devise_plan`, `do_shifts`, shift operators, the loop condition, related power expressions and combinations of integration, hypergeometric expansion, floats and hangs. PR #31000 references this very report.

I ran these candidates on master with the same tracing method.

- #11813 (the Python float example in the comments) and #14431 use `(x-t)**(-1/2)*t`. That integral, #17119's `x**0.5*(1+x)`, #26956's `x**1.5*(x-0.5)` and #25314's complex radical all raised `ValueError` at the parameter suitability test in `devise_plan` (line 1635). No shift passed its target.
- #6710's `exp(x**.5)` and #19575's exponential integral raised `TypeError` at `range(r - 1)` in `try_shifted_sum`. #27018 raised `PolynomialError` in `apart` from `try_lerchphi`. These failures precede planning.
- #10681 and #11078 returned hypergeometric antiderivatives. #14326's inverse Laplace example also returned. Their reported errors involve passing a float to `range(lu)` in `do_slater`.
- For #23494's exponent `0.5` and #4487's Meijer G with symbolic `n`, the shift comparisons all matched immediately. #22154's `sin(x)**2.0`, #6310's single hypergeometric term with exact fractions and #25877's second example (parentheses balanced with the denominator raised to `3/2`) returned unevaluated without entering the planner.
- #15471's logarithmic integral was in `heurisch` at my seven-second cutoff. I saw no call to `devise_plan` before then.

From the reported traces alone, #20669 fails in `try_shifted_sum`, #19773 reports an attribute error during formula construction and #29180 stalls in polynomial factorization. I did not rerun those reports, check historical versions, search mpmath's tracker or exhaustively test every slow integral.
