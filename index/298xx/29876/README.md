# 29876: Extension of `integrals.trigonometry`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29876](https://github.com/sympy/sympy/issues/29876) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2026-06-14 |
| **Updated** | 2026-06-17 |

## Body

We consider finding indefinite integrals of the following form:

$$
\prod_{i=1}^s\sin^{n_i}(a_ix+b_i) \prod_{j=1}^t \cos^{m_j}(c_jx+d_j)
$$

Here, $n_i$ and $m_j$ are non-symbolic integers (`Integer`) (this differs from #29836 in this respect).

Currently, $\sin^n(x)\cos^m(x)$ is supported by `sympy.integrals.trigonometry.trigintegrate` and is relatively fast. However, even a slight deviation from this form, such as the relatively small example `sin(x)*sin(2*x)*sin(3*x)`, takes a certain amount of time.

For functions of this form, when all $n_i$ and $m_j$ are nonnegative integers, the integrand can be transformed using `sincos_to_sum(expr.rewrite('sincos'))`, which makes integration easier. If negative exponents are included, the integral can be computed by substituting with $\tan$ and then applying `ratint`.

```python
t = Dummy('t')
half = tan(x/2)
expr = expand_trig(expr).rewrite(tan).subs(half, t)
ratint(cancel(expr*2/(1 + t**2)), t).subs(t, half)
```

Would it be possible to incorporate this method into `sympy.integrals.trigonometry.trigintegrate` so that integration of functions of this form can be made faster, or so that functions that could not previously be integrated can now be handled?

A similar approach could likely also be used for hyperbolic functions.
