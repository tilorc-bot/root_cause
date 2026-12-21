Both `Ordinal` and `OmegaPower` convert integers for equality but hash their own expression trees. A SymPy `Integer` on the left rejects both types, so reversing the operands can change the answer. A Python `int` lets either type decide, so two different objects can each equal the same integer while comparing unequal to one another.

I ran the 54 checks on SymPy `3de2294ddc` with CPython 3.13.18. The 17 failures break down as follows.

| Cause | Failing checks | Count |
| --- | --- | ---: |
| Different answers depending on the left operand | The symmetry checks against `S.Zero`, `Integer(2)` and `Integer(5)`, plus the implication through Python zero | 4 |
| Both ordinal types accept the same Python integer | `five: transitivity through 5` | 1 |
| Hashing ignores the equality conversions | All eight failing `equal implies same hash` checks, covering ordinals 0, 1, 2, 5 and the bare term for 5 | 8 |
| Consequences of those hash mismatches | The set and dictionary lookups in `zero`, the dictionary lookup and `len({term, 5})` in `five` | 4 |

## The two conversions

In `sympy/sets/ordinals.py`, `Ordinal.__eq__` uses `Ordinal.convert` before comparing tuples of terms (lines 124–136). The `terms` property returns `self.args` (lines 94–96).

```python
@classmethod
def convert(cls, integer_value: Integer | int) -> Ordinal:
    if integer_value == 0:
        return ord0
    return Ordinal(OmegaPower(ord0, integer_value))

def __eq__(self, other: object) -> bool:
    if not isinstance(other, Ordinal):
        if not isinstance(other, (Integer, int)):
            return NotImplemented
        other = Ordinal.convert(other)

    return self.terms == other.terms
```

In the same file, `OmegaPower.__eq__` (lines 35–40) converts the integer into a single term.

```python
def __eq__(self, other: object) -> bool:
    if not isinstance(other, OmegaPower):
        if not isinstance(other, (Integer, int)):
            return NotImplemented
        other = OmegaPower(0, other)
    return self.args == other.args
```

I traced the returns with `sys.settrace` and called the comparison methods directly. With `a = Ordinal.convert(5)` and `b = OmegaPower(0, 5)`, both `a.args == (b,)` and `a == Ordinal(b)` were true. In `a == 5 == b`, the first comparison constructed an ordinal and the second constructed a term. Both comparisons succeeded. For `a == b`, lines 133 and 38 each returned `NotImplemented`. Python fell back to identity, giving false in either order.

## Why the operand order matters

In `sympy/core/numbers.py`, `Integer.__eq__` (lines 2079–2084) handles Python integers directly and delegates the ordinal cases.

```python
if isinstance(other, int):
    return (self.p == other)
elif isinstance(other, Integer):
    return (self.p == other.p)
return Rational.__eq__(self, other)
```

In `Rational.__eq__` (lines 1627–1634), the distinction is whether sympification fails or returns an object outside `Number`.

```python
try:
    other = _sympify(other)
except SympifyError:
    return NotImplemented
if not isinstance(other, Number):
    # S(0) == S.false is False
    # S(0) == False is True
    return False
```

I used `two = Ordinal(OmegaPower(OrdinalZero(), Integer(2)))` from the issue. For each ordinal and term tested, `_sympify(x) is x` was true and `isinstance(x, Number)` was false. I traced `S.Zero == ord0`, `Integer(2) == two` and `Integer(5) == b` to the definite false at line 1634. Python stopped there. The reverse comparisons ran the conversions above and returned true. Python's `int.__eq__(0, ord0)` returned `NotImplemented`, so `0 == ord0` reached `Ordinal.__eq__` and succeeded. That explains both true links in `S.Zero == 0 == ord0` and the false endpoint comparison.

In a fresh process I intercepted only those `Rational.__eq__` calls with an `Integer` on the left and either ordinal type on the right, returning `NotImplemented`. Exactly the four failures in the first row disappeared.

## Hashes and container lookups

The hash methods use three different inputs.

| Method | Source | Relevant line |
| --- | --- | --- |
| `Ordinal.__hash__` | `sympy/sets/ordinals.py` 138–139 | `return hash(self.args)` |
| `OmegaPower.__hash__` | `sympy/sets/ordinals.py` 42–43 | `return Basic.__hash__(self)` |
| `Integer.__hash__` | `sympy/core/numbers.py` 2125–2126 | `return hash(self.p)` |

In `sympy/core/basic.py`, `Basic.__hash__` computes `h = hash((type(self).__name__,) + self._hashable_content())` (line 351). The inherited `_hashable_content` returns `self._args` (line 363).

I independently hashed `()`, `(b,)` and `("OmegaPower", ord0, Integer(5))`. These matched the hashes of `ord0`, `a` and `b`, respectively. With `PYTHONHASHSEED=0` the hashes were 5740354900026072187, −3941054104059586759 and −9118068879307142732. The corresponding integer hashes were 0, 5 and 5. The trace showed no calls to the ordinal comparison methods during any of the four failing container operations. The different hashes let Python rule out a match before testing equality.

I repeated the checks with temporary hash methods that assigned the corresponding integer hash to the finite examples, leaving equality unchanged. All eight hash checks and four container checks now passed. The five equality failures remained. With matching hashes, Python compared the stored key on the left. I found `S.Zero in {ord0}` true and `ord0 in {S.Zero}` false.

This experiment also reproduced the insertion-order observation from the comments. On master all six permutations of `(5, a, b)` produced sets of size three. With matching hashes, inserting 5 first gave size one because it compared equal to both later keys. Starting with either ordinal representation gave size two because the two representations remained unequal. This accounts for the additional failing order check in that experiment.

As a separate control, I intercepted comparisons with `int` and `Integer` and returned `NotImplemented` in place of the ordinal conversions. Suppressing only the `Ordinal` conversion left four failures involving the bare term. Suppressing only the `OmegaPower` conversion left twelve involving ordinals. Either change broke the chain through 5. With both conversions suppressed, all 17 failures disappeared with the original hashes. The conditional checks then passed because the cross-type equalities were false. These experiments isolate the dependencies and leave the choice of equality semantics open.

## Related issues

**#29662 is a duplicate.** I ran both examples on master. For each of `Ordinal.convert(5)` and `OmegaPower(0, 5)`, the pair `(x == 5, hash(x) == hash(5))` was `(True, False)`. These are the very same inputs, conversions and hash computations as the two Python integer hash failures in the `five` group. The earlier issue covers that bug in full. This discussion also exposes the symmetry and transitivity failures.

I excluded the following candidates.

- **#31288 F10** also used `Ordinal.__hash__`, but two representations of omega had equal `terms` and different `args`. At `d41110f355` from November 15, `w.args` was empty and `(1 + w).args` contained one term. I got `(True, False, 2)` for equality, hash agreement and set size. The mismatch persisted when both ordinal methods declined integers. On master both argument tuples contain the same term and the result is `(True, True, 1)`. The finite integer mismatches reproduced on both revisions.
- **#29691** concerns subclass identity. With `class Foo(Ordinal): pass`, I found `Foo() == Ordinal()` true with equal empty tuples and equal hashes, even with integer comparisons disabled. **#14752** questions the custom equality design without reporting a specific comparison or hash failure.
- **#31457** produced `TypeError` for `OmegaPower(1, 1) >= b` and `OmegaPower(0, 1) < 0`. Those exercise ordering. **#29753** concerns arguments to the zero constructor. **#8668**, **#29649** and **#29473** concern ordinal arithmetic support, exponentiation and printing respectively.
- **#5072** and **#5720** concern integer hashing itself. I found matching hashes for `S.One` and 1. **#26519** takes the Python integer branch because `False` is an `int` instance. In **#26791**, the local modular integer `FF(11)(3)` sympified to `Integer(3)`, so the comparison with −8 used two integers and bypassed line 1634.
- **#31279 N15** concerns infinity and rational hashes. I reproduced both mismatches, but `_sympify(Fraction(1, 2))` yielded `S.Half` and infinity has its own comparison. **#5347**, **#11707**, **#19915**, **#25151** and **#26624** concern comparisons or hashing involving floating-point numbers. **#7998** concerns triangle vertex order. None uses the ordinal conversions.

I searched issue titles, bodies and comments in both local trackers for ordinal class names, issue references, comparison methods, asymmetry, transitivity and hash inconsistencies. I did not search the separate discussions archive or test historical versions of the unrelated numeric reports. The mirror omits review threads and the linked pull requests. I tested the listed small finite examples and omega on CPython, without checking arbitrary subclasses, other interpreters, the Flint backend or the full SymPy test suite.
