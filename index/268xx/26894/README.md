# 26894: Organized table of special values of trigonometric functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26894](https://github.com/sympy/sympy/issues/26894) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2024-08-01 |
| **Updated** | 2024-09-29 |

## Body

Currently, tables containing special values of trigonometric and inverse trigonometric functions are scattered across multiple locations within the codebase. Examples include:

- `sympy.functions.elementary._trigonometric_special.cos_table`
- `sympy.functions.elementary.trigonometric.InverseTrigonometricFunction`
  - `_asin_table`
  - `_atan_table`
  - `_acsc_table`

There are also other places within the function where tables are generated. By implementing a bidirectional dictionary, I believe we can achieve more readable code.

```python
class BiDict(Generic[T, U]):
    def __init__(self, init: dict[T, U | Iterable[U]]):
        self._direct: dict[T, U] = {}
        self._inverse: dict[U, T] = {}
        for k, v in init.items():
            if isinstance(v, Iterable):
                for _v in v:
                    self._inverse[_v] = k
                self._direct[k] = _v
            else:
                self._direct[k] = v
                self._inverse[v] = k

    def direct(self, x: T) -> U | None:
        return self._direct.get(x)

    def inverse(self, y: U) -> T | None:
        return self._inverse.get(y)
```

Since SymPy has non-trivial transformations, I want the inverse transformation to be able to have multiple values.

```python
cos_table = BiDict(
    {S.Zero: S.One,
     S.Half: S.Zero,
     Rational(1, 3): S.Half,
     Rational(1, 4): sqrt(2)/2,
     Rational(1, 5): (sqrt(5) + 1) / 4,
     Rational(2, 5): (sqrt(5) - 1) / 4,
     Rational(1, 6): sqrt(3) / 2,
     Rational(1, 8): [sqrt(2 + sqrt(2))/2,
                      sqrt((2 + sqrt(2))/4)],
     Rational(3, 8): [sqrt(2 - sqrt(2))/2,
                     sqrt((2 - sqrt(2))/4)],
     Rational(1, 10): [sqrt(2)*sqrt(5 + sqrt(5))/4,
                       sqrt((5 + sqrt(5))/8)],
     Rational(3, 10): [sqrt(2)*sqrt(5 - sqrt(5))/4,
                       sqrt((5 - sqrt(5))/8)],
     Rational(1, 12): [sqrt(2)*(sqrt(3) + 1) / 4,
                       (sqrt(6) + sqrt(2)) / 4],
     Rational(5, 12): [sqrt(2)*(sqrt(3) - 1) / 4,
                       (sqrt(6) - sqrt(2)) / 4],
    })
```

Please note that this covers all cases where the denominator is 2, 3, 4, 5, 6, 8, 10, and 12.

```python
def cos_eval(arg): # partial
    from sympy.functions.elementary.trigonometric import _pi_coeff
    pi_coeff = _pi_coeff(arg)
    if pi_coeff.is_Rational:
        sign = 1
        if pi_coeff > S.One:
            pi_coeff = 2 - pi_coeff
        if pi_coeff > S.Half:
            pi_coeff = S.One - pi_coeff
            sign = -1
        c = cos_table.direct(pi_coeff)
        if c is None:
            if (new_arg := pi_coeff * S.Pi) != arg:
                from sympy.functions.elementary.trigonometric import cos
                return sign * cos(new_arg)
            return None
        return sign * c
```

In the current code, for example, `cos(pi/24)` is rewritten as `sqrt`, but `acos(cos(pi/24))` does not become `pi/24`. I believe it would be more consistent if `eval` only referenced the table and left tasks such as partial fraction decomposition to `rewrite(sqrt)`.

```python
def cos_rewrite_sqrt(arg, **kwargs): # partial
    from sympy.functions.elementary.trigonometric import _pi_coeff
    pi_coeff = _pi_coeff(arg)
    if pi_coeff.is_Rational:
        sign = 1
        if pi_coeff > S.One:
            pi_coeff = 2 - pi_coeff
        if pi_coeff > S.Half:
            pi_coeff = S.One - pi_coeff
            sign = -1

        # Partial fraction decomposition
        _table = {15: (6, 10),
                    20: (4, 5),
                    24: (6, 8),
                    30: (5, 6),
                    40: (8, 10),
                    60: (10, 12)}
        if pi_coeff.q in _table:
            # a, b = _table[pi_coeff.q]
            # assert pi_coeff == Rational(pi_coeff.p, a) - Rational(pi_coeff.p, b)
```

1/120 is available in `sympy.functions.elementary.trigonometric._table2`, but I think calculating from the half-angle formula will result in a simpler expression.

The sine function can be calculated using `sin(x) = cos(pi/2 - x)`, so if we also prepare a `tan_table`, I believe we can cover the special values of trigonometric and inverse trigonometric functions.

