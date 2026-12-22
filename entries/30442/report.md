# Cause of issue 30442

`manualintegrate` computes an antiderivative that is `nan`, and its cleanup step then turns that `nan` into 0. The `nan` appears because the trigonometric substitution integrates with the phase as a symbolic parameter `z`, and the generic `ratint` answer is 0/0 at the value needed here, `z = tan(-pi/4) = -1`. The one failing check, `definite integral with manual=True`, fails for this reason.

## What goes wrong

**1. The phase is made a parameter, and its value is put in after integrating.** The two `cot` arguments are `u = x + pi/4` and `2*u - pi/4`. In `sympy/integrals/manualintegrate.py`, `parametrize_phase` (line 2391, inside `bioche_substitution`) replaces the leftover phase by a symbol `z`:

```python
(expr_sc.xreplace({s: z*c}), {c: (1 + z**2)**-1}, {}, tan(phase), Eq(cos(phase), 0)),
```

`ReparameterizationRule.eval` (line 335) puts the value back at the end:

```python
return self.substep.eval().xreplace(self.replacements)
```

With `t = tan(x + pi/4)`, the part that goes to `ratint` is `(t*z - 1)/(t**3*z - 3*t**2 - 3*t*z + 1)`.

**2. The generic logarithm is undefined at `z = -1`.** `ratint` returns, with `z` symbolic,

```
RootSum(108*w**3*z**2 + 108*w**3 - 9*w*z**2 - 9*w + 2*z,
        Lambda(w, w*log(t + (-36*w**2*z**2 - 36*w**2 - 6*w*z**3 - 6*w*z + z**2 + 3)/(z**3 - z))))
```

The denominator `z**3 - z` comes from `ratint_logpart` in `sympy/integrals/rationaltools.py`, which inverts a leading coefficient modulo the residue polynomial `q`:

```python
inv, coeffs = h_lc.invert(q), [S.One]
```

This is valid for generic `z`. The discriminant of `q` is `314928*(z - 1)**2*(z + 1)**2*(z**2 + 1)**2`, so at `z = 1` and `z = -1` two residues coincide and the inverse has a pole. At `z = -1` the residues are 1/3, -1/6, -1/6. The integrand itself is regular in `z` there and its three poles in `t` stay distinct, so only the form of the answer breaks down. The condition stored with the substitution, `Eq(cos(phase), 0)`, covers only the pole of `tan(phase)`, not this case.

**3. `nan` becomes 0.** The last step of `manualintegrate` (line 4142) is

```python
def _remove_additive_constants(expr, var):
    if not expr.has(var):
        return S.Zero
```

`nan` does not contain `x`, so it is dropped as a constant of integration. The definite integral is then `0 - 0`. Plain `integrate` also calls `manualintegrate`, and also returns 0 here.

Step 2 is why there is no correct answer. Step 3 is why the failure is a silent 0 and not `nan`.

## How I know

All runs are on `3de2294ddc` unless a commit is named.

| Experiment | Result |
|---|---|
| Evaluate the rule tree before and after `z` is replaced | a `RootSum` expression before, `nan` after; `manualintegrate` returns 0 |
| Put `z = -1` into the integrand before `ratint` runs, changing nothing else | the reported integral is 0.2464242240, the correct value |
| Integrate over [0.55, 0.75] with the generic antiderivative at `z` near -1 (reference 0.187028711896) | `z = -1 + 1e-3`: 0.187013557; `z = -1 + 1e-6`: 0.187028697; `z = -1`: `nan` |
| Substitute `z = -1` in the pieces of the `RootSum` by hand | polynomial `2*(3*w - 1)*(6*w + 1)**2`, numerator `-4*(3*w - 1)*(6*w + 1)`, denominator 0: 0/0 at every root |
| Print what `invert` returns in `ratint_logpart` | denominator `z**3*(z - 1)**2*(z + 1)**2` |
| Make the cleanup step keep `nan` | `manualintegrate` returns `nan`, not 0 |
| Same integrand with other phases, comparing the derivative with the integrand at `x = 0.6` | leftover phase `pi/4` or `-pi/4` (three cases): 0. Leftover phase `pi/3`, `pi/6`, `-pi/6`, `1/2`, `0`, `pi/2`: correct |

History, from running the integrand on four commits:

| Commit | `manualintegrate` returns |
|---|---|
| before `fcef006ae1` | an expression with unevaluated integrals |
| `fcef006ae1` (merge of PR #30323, which added the phase parameter) | `nan` |
| `6856a0953e`, the parent of `ed5e2f9b47` | `nan` |
| `ed5e2f9b47` (added `_remove_additive_constants`) | 0 |

The comment on the issue suggests that the rule chain ends early. It does not: the chain runs to the end and produces `nan`.

## What I did not check

- Other integrands of this family, beyond the phases in the table. Other rational functions will be degenerate at other values of `z`.
- The other three ways `parametrize_phase` can choose `z`, and the half-angle fallback. They substitute the value in the same way, but I did not look for a failing example.
- Whether other rules can produce a `nan` that the cleanup step hides.
- The SymPy test suite, since the experiments were temporary patches in scratch scripts.

## Related issues

**Candidate**

- #31287, item H5 only (`rationaltools.py`, `ratint_logpart`). It reports step 2: with a symbolic parameter, `ratint` gives an answer that is `nan` where two residues coincide, and it names the same `h_lc.invert(q)` line. I ran its example `1/((x - a)*(x - 1)*(x + 2))` at `a = 4` and got `nan`, while integrating with `a = 4` from the start works. There the user substitutes the value; here `manualintegrate` does it internally. H5 does not cover step 3.

**Considered and rejected**

- #30443 (`A*x/(a*x**2 + b*x + c)` gives 0 at `a = b = 0`): the 0 is already in the rule tree's own result, in the branch for `a = b = 0`. The phase rule is not used and no `nan` is involved.
- #30441 (`x**m*(a + b*x**n)**p`): the same finding, with the 0 in the `Eq(a, 0)` branch.
- #30448 (`(exp(I*x) + exp(-I*x) + 1)/(a + b*x)`): the phase rule is not used. The discussion there points to branch cuts in `Expr._eval_interval`.
- #30599 (`1/(1 + exp(n*x))` at `n = 0`): the phase rule is not used, and the answer contains no `RootSum`.
- #30438 (`sqrt((a*x + b)/(c*x + d))`): an algebraic integrand that is wrong at `c = 0`. Rejected from reading only.
- #30908: wrong for a positive symbol; its author suspects the rule cache. Rejected from reading only.
- #30319, item 3 (a wrong 0 over the whole real line): the integrand mixes polynomials with `sin(x)` and `cos(x)`, which have no phase difference. Rejected from reading only.
- #31320 (0 for a `Sum` of `DiracDelta`): its report traces the 0 to `meijerint`. Rejected from reading only.
- #30837 (cubic formula wrong at special parameters): a similar idea, but in the solvers.
- #31179 (wrong `RootSum` derivatives): concerns differentiation, which is not used here.
- #15494 (`nan` from `manualintegrate`, closed): a division by zero in `u`-substitution, and older than this rule.

**How I searched.** I listed the issues opened since 25 July 2026 that mention integration and read those whose titles looked close. I searched all items for the rule and function names, and for `nan` together with `RootSum`, `ratint` or `manualintegrate`. I also extracted one-line `integrate`, `manualintegrate` and `Integral` calls from all issues, kept those with at least two trigonometric functions and a sum or difference in an argument, and ran the 9 that remained. Eight ran to the end and one (#12614) did not parse. The phase parameter was used only for this issue's own integrand.

**Not searched.** Integrals written over several lines, in LaTeX or in images; those whose integrand is defined on a separate line; and the mpmath tracker. Of the long review issues, I searched #31287, #31017 and #31275 by keyword and did not read them in full.
