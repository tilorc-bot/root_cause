# 29836: integrate(sin(x)**n*cos(x)**m, x) stalls for symbolic integer exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29836](https://github.com/sympy/sympy/issues/29836) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2026-06-05 |
| **Updated** | 2026-06-06 |

## Body

### Description

Integrating

```python
n, m = symbols('n m', integer=True)
integrate(sin(x)**n*cos(x)**m, x)
```

appears to stall indefinitely.

The current `trigintegrate` implementation is based on parity-dependent and size-dependent reduction formulas. Many branches require determining properties such as

```python
n.is_odd
m.is_odd
n < m
Abs(n) > Abs(m)
```

which are undecidable for generic symbolic integer exponents.

As a result, the algorithm does not appear to have a suitable symbolic fallback for the general case.

### Expected behavior

Rather than attempting parity-dependent reductions indefinitely, SymPy could return a compact symbolic representation.

For example,

$$
\int \sin^n(x)\cos^m(x),dx=\frac12 B_{\sin^2(x)}\left(\frac{n+1}{2},\frac{m+1}{2}\right),
$$

where $B_z(a,b)$ is the incomplete beta function.

This formula is valid for symbolic parameters and avoids any need to determine parity or compare exponents.

On wolfram alpha we get the following result,

<img width="636" height="109" alt="Image" src="https://github.com/user-attachments/assets/170840ad-c3dd-46ef-8d8c-8d35afb67498" />

where $_2F_1(a;b;c;x)$ is the Hypergeometric Function.

### Possible improvements

1. Detect when exponent parity/order cannot be determined and immediately return an incomplete-beta representation.

2. Investigate whether a hypergeometric or orthogonal-polynomial representation (Jacobi, Gegenbauer, Legendre, etc.) would be preferable.

3. Use a finite summation representation when parity is known but explicit expansion would be expensive.

At minimum, it seems preferable to return a compact special-function result than to spend unbounded time searching for a reduction path that depends on information unavailable for symbolic exponents.

