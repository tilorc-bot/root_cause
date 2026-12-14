# 29882: integration of `sin(x)**n * cos(x)**m` with non-integer exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29882](https://github.com/sympy/sympy/issues/29882) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-15 |
| **Updated** | 2026-06-15 |

## Body

SymPy is currently able to integrate many expressions of the form

```python
sin(x)**n * cos(x)**m
```

when `n` and `m` are integers, but it fails on cases involving non-integer exponents despite these integrals having elementary or hypergeometric antiderivatives.

#### Case 1: Only one exponents is non-integer

```python
integrate(sin(x)**3 * cos(x)**Rational(3, 2), x)
```

Expected antiderivative (one possible form):

$$
\int \sin^3(x)\cos^{3/2}(x),dx =
-\frac{2}{5}\cos^{5/2}(x)
+\frac{2}{9}\cos^{9/2}(x)
+C.
$$

More generally, SymPy should be able to find an elementary antiderivative after the substitution (u=cos(x)).

<img width="1085" height="372" alt="Image" src="https://github.com/user-attachments/assets/d8f6e829-7fa3-4d7b-98fc-d5f9e7dc6c2a" />

#### Case 2: Both exponents are non-integer

```python
integrate(sin(x)**Rational(7, 2) * cos(x)**Rational(3, 2), x)
```

One valid antiderivative is

$$
\frac{2}{9}\sin^{9/2}(x)
{}_2F_1\left(
-\frac14,\frac94;\frac{13}{4};\sin^2(x)
\right)
+C.
$$

Equivalent hypergeometric, incomplete beta, or simplified forms would also be acceptable.

