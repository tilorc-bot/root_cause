# 30495: integrate leaves 1/(x*sqrt(exp(x))) unevaluated for unconstrained x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30495](https://github.com/sympy/sympy/issues/30495) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-12 |
| **Updated** | 2026-09-13 |

## Body

### Description

`integrate` leaves this unevaluated for an unconstrained symbol:

```python
x = symbols("x")
integrate(1/(x*sqrt(exp(x))), x)
```

returns:

```python
Integral(1/(x*sqrt(exp(x))), x)
```

With `x` known real:

```python
x = symbols("x", real=True)
integrate(1/(x*sqrt(exp(x))), x)
```

the integrand becomes `exp(-x/2)/x` and `meijerint` returns:

```python
Ei(x*exp_polar(I*pi)/2)
```

### Investigation

Tracing `_eval_integral` showed the real case reaches `meijerint` after the assumption-aware simplification. The `exp_polar(I*pi)` form is intentional branch handling in `meijerint`/`Ei`.

For unconstrained `x`, `sqrt(exp(x)) -> exp(x/2)` is not valid in general because `x` may be complex.

Would an assumption-aware path in `integrate` be appropriate here, while preserving the current behavior for general complex symbols?

Related: #30437

