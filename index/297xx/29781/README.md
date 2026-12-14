# 29781: `Expr.equals()` returns `False` for mathematically equal expressions derived from `Matrix.exp()`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29781](https://github.com/sympy/sympy/issues/29781) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2026-05-18 |
| **Updated** | 2026-05-19 |

## Body

## Description
For a $2\times 2$ matrix `M`, the eigenvalues of  $\exp(M x)$ are $\exp(\lambda_1 x)$ and $\exp(\lambda_2 x)$, where $\lambda_1$, $\lambda_2$ are the eigenvalues of $M$. Hence, the larger eigenvalue of $\exp(Mx)$, computed from its trace and determinant via the quadratic formula, must equal $\exp(\lambda_1 x)$ where $\lambda_1$ is the larger eigenvalue of $M$.

When I try to verify this identity with SymPy using `Expr.equals()`, it returns `False` in both cases (with and without prior `simplify`). According to the documentation, `equals()` should return `True` if the expressions are mathematically equal, `False` if they are not, and `None` if SymPy cannot decide. Returning `False` here is incorrect --- `True` (or at least `None`) would be acceptable.

## Minimal reproducer
```python
# /// script
# requires-python = ">=3.14"
# dependencies = ["sympy>=1.14.0"]
# ///

from sympy import symbols, Matrix, sqrt, exp, simplify


def main() -> None:
    x = symbols("x", real=True, positive=True)

    m = Matrix([[1, 2], [3, 4]])
    p = (m * x).exp()

    trm, detm = m.trace(), m.det()
    trp, detp = p.trace(), p.det()

    ev1m = (trm + sqrt(trm**2 - 4*detm)) / 2          # larger eigenvalue of m
    ev1p = (trp + sqrt(trp**2 - 4*detp)) / 2          # larger eigenvalue of exp(m*x)

    ev1p_2 = exp(ev1m * x)                            # should equal ev1p

    print(ev1p.equals(ev1p_2))                        # -> False (expected: True or None)
    print(simplify(ev1p).equals(simplify(ev1p_2)))    # -> False (expected: True or None)


if __name__ == "__main__":
    main()
```

## Actual output

```
False
False
```

## Expected output

```
True
True
```

or, if SymPy cannot prove the equality:

```
None
None
```
## Environment

- Python 3.14
- SymPy 1.14.0


