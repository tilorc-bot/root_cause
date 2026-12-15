# Why OmegaPower comparisons raise TypeError

I ran all 26 checks on SymPy `3de2294ddc` with Python 3.13.18, tracing calls, lines and exceptions with `sys.settrace`. Ten comparisons fail during operator dispatch. Five more reach a comparison method that tries to represent zero as a single term.

Here `a = OmegaPower(1, 1)`, `b = OmegaPower(0, 5)` and `u = OmegaPower(0, 1)`.

| Failing checks | Count | Where they fail |
| --- | ---: | --- |
| Both `>=` and `<=` for each of `(a, b)`, `(b, a)`, `(a, a)`, plus `u <= b` | 7 | Neither term handles the operator |
| `u > 0`, `u <= 0`, `u >= 0` | 3 | Neither operand handles the operator |
| `u < 0`, `a < 0`, `u < Integer(0)` | 3 | Zero conversion fails inside `__lt__` |
| `u == 0`, `u != 0` | 2 | Zero conversion fails inside `__eq__` |

## Operator dispatch

In `sympy/sets/ordinals.py` the comparison definitions in `OmegaPower` are limited to these two methods (lines 8, 35, 45 and the next class at 57).

```python
class OmegaPower(Basic):
    ...
    def __eq__(self, other: object) -> bool:
        ...
    def __lt__(self, other: OmegaPower | Integer | int) -> bool:
        ...

class Ordinal(Basic):
```

I inspected the resolved methods. `OmegaPower.__ge__`, `__le__` and `__gt__` all come from `object`. Direct calls to `a.__ge__(b)` and `b.__le__(a)` return `NotImplemented`. Those are the two methods Python tries for `a >= b`. Python does not derive a non-strict comparison from `<` and `==`. All seven term comparisons in the first row raised without executing any code in `ordinals.py`, even for identical operands.

For `a > b`, the reflected operation `b.__lt__(a)` returns `True`. For `u > 0`, the reflected operation is `int.__lt__(0, u)`, which returned `NotImplemented`. The reflected integer methods for `<=` and `>=` also declined. All three operators still raised when I replaced 0 with 2, while `2 > u` returned `True`. The three failures in the second row are independent of the value zero.

The passing `Ordinal(a)` and `Ordinal(b)` controls enter a separate class with its own methods (lines 152–159).

```python
    def __le__(self, other: Ordinal | Integer | int) -> bool:
        return (self == other or self < other)

    def __gt__(self, other: Ordinal | Integer | int) -> bool:
        return not self <= other

    def __ge__(self, other: Ordinal | Integer | int) -> bool:
        return not self < other
```

## Conversion of zero

In the same file, `OmegaPower.__lt__` (lines 45–50) and `OmegaPower.__eq__` (lines 35–40) both use the integer operand as a multiplicity.

```python
    def __lt__(self, other: OmegaPower | Integer | int) -> bool:
        if not isinstance(other, OmegaPower):
            try:
                other = OmegaPower(0, other)
            except TypeError:
                return NotImplemented
```

```python
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, OmegaPower):
            if not isinstance(other, (Integer, int)):
                return NotImplemented
            other = OmegaPower(0, other)
        return self.args == other.args
```

A positive finite ordinal n has the single term ω⁰·n. Zero has an empty sequence of terms. The attempted `OmegaPower(0, 0)` violates the multiplicity check in `OmegaPower.__new__` (lines 17–20).

```python
        if isinstance(b, int):
            b = Integer(b)
        if not isinstance(b, Integer) or b <= 0:
            raise TypeError("multiplicity must be a positive integer")
```

For all three `<` failures, the trace reached line 20 and then lines 49–50. Directly calling `u.__lt__(0)` or `u.__lt__(Integer(0))` returned `NotImplemented`, as did each zero's reflected `__gt__(u)`. Python then raised the unsupported-comparison error. The positive controls reached the multiplicity comparison on line 52.

For `==`, line 39 lets the constructor's own `TypeError` escape. The `!=` trace entered `Basic.__ne__` in `sympy/core/basic.py` (lines 563–572), whose body is `return not self == other`, and followed the same path. With two terms, equality compares their arguments directly, so `a != b` succeeds.

I repeated the checks with an in-memory wrapper around `OmegaPower.__new__` that raised a distinct exception outside the `TypeError` hierarchy whenever the multiplicity was zero. Exactly the last five failures changed to that exception. The wrapper recorded exponent 0 and multiplicity 0 in each case, four Python integers and one SymPy `Zero`. All other results stayed the same.

For the passing `Ordinal(u) < 0` control, `Ordinal.__lt__` called `Ordinal.convert` (lines 125–128), which takes a separate path.

```python
        if integer_value == 0:
            return ord0
        return Ordinal(OmegaPower(ord0, integer_value))
```

I verified `Ordinal.convert(0) is ord0` and `ord0.terms == ()`. Line 150 then compared the term counts, giving `1 < 0`, hence `False`.

## Related issues

I found no other issue with either failure. I searched the SymPy and mpmath issue titles, bodies and comments for variants of `OmegaPower`, `Ordinal`, `ord0`, the module path, Cantor normal form, the multiplicity error and the issue number. I also checked references to term access via `omega` and `w`. The direct references in #31468 and #31690 are pull requests about this report.

The closest candidates were these.

- **#29662** uses the same equality conversion with 5. I found that both `OmegaPower(0, 5)` and `Ordinal.convert(5)` compare equal to 5 but hash differently from 5. Conversion succeeds. The discrepancy is between hashing and equality.
- **#31086** concerns cross-type equality. I reproduced `Integer(0) == ord0` as false and `ord0 == Integer(0)` as true. This involves the empty ordinal. Neither direction attempts a zero-multiplicity term. The discussion of `OmegaPower(0, 5)` also uses a valid positive multiplicity.
- **#29691** concerns subclass behaviour. I reproduced `Foo() == Ordinal()` for an empty `Ordinal` subclass. Both term tuples are empty, so no term comparison runs.
- **#31288 F10** concerns hashing equivalent representations of ω. On this checkout `omega` and `1 + omega` compare equal, hash equally and give a one-element set.
- **#29753** concerns passing terms to `OrdinalZero`. I tried `OrdinalZero(a, u)` and got an argument-count error in its constructor before any comparison.
- **#14752** questions equality design without reporting either failing operation. **#17708** concerns noncommutative `Expr` comparisons, which `OmegaPower` does not inherit. **#8668** requests ordinal arithmetic before the module existed. **#29473** concerns LaTeX output and **#29649** concerns exponentiation.

I did not search unmirrored review threads, external links or reports using unrelated terminology. I did not test historical versions, negative integers, custom comparison implementations or the full SymPy suite.
