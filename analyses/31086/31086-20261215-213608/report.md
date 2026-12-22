`Ordinal.__eq__` and `OmegaPower.__eq__` each convert an integer into their own representation before comparing. A finite ordinal and its single term can therefore both equal Python `5` while comparing unequal to each other. SymPy’s `Integer(5)` rejects both when it compares first. The ordinal and term hashes still depend on their distinct representations.

I ran the 42 checks on SymPy `3de2294ddc`. The 22 failures fall into three groups. I ran the experiments in fresh Python processes and kept instrumentation local to each process.

## Equality depends on operand order and the intermediate value

**Six failures** cover the two comparisons involving `S.Zero` and `ord0`, symmetry with `Integer(2)` and with `Integer(5)` for both representations of five, and transitivity through Python `5`.

In `sympy/sets/ordinals.py`, `Ordinal.convert` and `Ordinal.__eq__` (lines 124–136) use these rules.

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

In the same file, `OmegaPower.__eq__` (35–40) converts to a single term.

```python
if not isinstance(other, OmegaPower):
    if not isinstance(other, (Integer, int)):
        return NotImplemented
    other = OmegaPower(0, other)
return self.args == other.args
```

I called the special methods directly and used `sys.settrace` to follow the actual operators. Each row below held for `o = ord0`, the explicitly constructed ordinal two, `a = Ordinal.convert(5)`, and `b = OmegaPower(0, 5)`, with the corresponding Python integer `n`.

| Comparison | Left method returned | Operator result |
|---|---|---|
| `o == n` | `True` | `True` |
| `n == o` | `NotImplemented` | `True` via the ordinal or term |
| `o == Integer(n)` | `True` | `True` |
| `Integer(n) == o` | `False` | `False` |

For the last row, including `S.Zero`, the trace ended in `sympy/core/numbers.py`. `Integer.__eq__` (2079–2084) falls through to `return Rational.__eq__(self, other)`. There `other = _sympify(other)` leaves each object unchanged. Both ordinal types fall into the `if not isinstance(other, Number):` branch, which executes `return False` (1626–1634), ending dispatch. `S.Zero == 0` takes the direct `return (self.p == other)` branch.

I verified `a.terms == (b,)` and `b.args == (ord0, Integer(5))`. The two conversions above therefore give `a == 5 == b`. But both `a.__eq__(b)` and `b.__eq__(a)` returned `NotImplemented`. Python falls back to identity for equality, so `a == b` is false.

## Hashing and container lookups

**Nine failures** are the six hash checks against Python and SymPy integers at zero and five, both dictionary lookups and the size of `{0, ord0}`.

| Method | Source and returned hash |
|---|---|
| `Ordinal.__hash__` | `sympy/sets/ordinals.py:139` — `return hash(self.args)` |
| `OmegaPower.__hash__` | Same file, line 43 — `return Basic.__hash__(self)` |
| `Basic.__hash__` | `sympy/core/basic.py:351` — `h = hash((type(self).__name__,) + self._hashable_content())` |
| `Integer.__hash__` | `sympy/core/numbers.py:2126` — `return hash(self.p)` |

`Basic._hashable_content` returns `self._args` (line 363). I independently hashed `()`, `(b,)` and `('OmegaPower', ord0, Integer(5))`. They matched the hashes of `ord0`, `a` and `b` respectively. None matched the corresponding integer hash. For example, `hash(ord0)` was 5740354900026072187 and both integer zeros hashed to 0.

I logged calls to all three equality methods during container operations. Neither failed lookup nor insertion into `{0, ord0}` called them. The different hashes exclude the other key before equality is tried. In a separate process I forced just these three objects to hash to 0, 5 and 5, leaving comparisons unchanged.

| Operation | Original | Forced hashes |
|---|---|---|
| `0 in {ord0: 1}` | False | True |
| `len({0, ord0})` | 2 | 1 |
| `Integer(5) in {a: 1}` | False | True |
| `a in {Integer(5): 1}` | False | False |
| `len({5, a, b}), len({a, b, 5})` | (3, 3) | (1, 2) |

With matching hashes, the reversed lookup called `Integer.__eq__` on the stored key and got `False`. The last row explains why the insertion-order check passes on master. With matching hashes, storing 5 first merges both ordinal keys into it. Storing the two ordinal keys first keeps them distinct.

## Substitution exposes different operations

**Seven failures** are conditional on equality. The comparisons convert only the other operand locally. Calling a function or operator on the ordinal still supplies a `Basic` outside the `Expr` hierarchy (`class Ordinal(Basic):`, `sympy/sets/ordinals.py:57`).

* **Sine.** With caching disabled I traced `sin(0)` and `sin(S.Zero)` into `sin.eval` as `Zero` after `args = list(map(sympify, args))` in `sympy/core/function.py:334`. Both took `if arg.is_Number:`, then `elif arg.is_zero:` and `return S.Zero` in `sympy/functions/elementary/trigonometric.py:324–328`. For `ord0`, `arg.is_Number` was false. Line 363 called `_imaginary_unit_as_coefficient(arg)`, whose line 43 is `return arg.as_coefficient(S.ImaginaryUnit)`. `OrdinalZero` lacks that method, hence the `AttributeError`.
* **Adding Rational, Fraction, Float or float.** For all four representations of one half, `Ordinal.__add__` tried `other = Ordinal.convert(other)` (161–166). I traced each through `OmegaPower.__new__` at lines 19–20, where `if not isinstance(b, Integer) or b <= 0:` raises `TypeError`. Addition catches it and executes `return NotImplemented`. I also called each right operand's `__radd__` directly. All four returned `NotImplemented`, leaving Python to raise `TypeError`. For the SymPy operands I traced the reflected calls to the wrapper in `sympy/core/decorators.py:247–248`, where `if not isinstance(other, expectedcls):` triggered `return retval` with `expectedcls=Expr` and `retval=NotImplemented`. The integer control `two + 1` succeeded.
* **Subtracting 1 and dividing by 2.** I inspected the ordinal's method resolution order (`Ordinal, Basic, Printable, object`). It provides neither `__sub__` nor `__truediv__`. The corresponding `int.__rsub__` and `int.__rtruediv__` calls returned `NotImplemented`. Both operations on `Integer(2)` gave 1.

To separate these observations from the comparison defect, I temporarily intercepted only the two ordinal equality methods for `int` and `Integer` arguments and returned `NotImplemented` there. All 42 checks then passed. Direct calls to `sin(ord0)` and ordinal subtraction still raised the same exceptions. The conditional checks expose what goes wrong when these objects are treated as interchangeable. They do not establish an independent requirement for ordinal trigonometry or arithmetic with fractions.

## Related issues

**#29662** reports both finite hash failures. I ran its two comparisons on master, also with caching disabled. For each of `Ordinal.convert(5)` and `OmegaPower(0, 5)`, `(x == 5, hash(x) == hash(5))` gave `(True, False)`. The method traces and independent tuple hashes above identify the same two conversion paths and the same two hash calculations.

I excluded the following candidates.

* **#31288 F10** involves two ordinals. At its cited revision `2542c76f56`, I got `(True, False, 2)` for `(w == 1 + w, hash(w) == hash(1 + w), len({w, 1 + w}))`. The old `OrdinalOmega` had empty `args` and nonempty `terms`. On master `w.args == w.terms` and the hashes agree. The finite integer failures reproduce on both revisions even with matching ordinal `args` and `terms`.
* **#29691** has `Foo() == Ordinal()` for an empty subclass of `Ordinal`. I got true, two empty term tuples and equal hashes. Both operands already satisfy the ordinal type test, so integer conversion never runs. **#14752** questions the custom equality method generally without identifying a failing comparison.
* **#31457** reproduced for `OmegaPower(1, 1) >= b` and `OmegaPower(0, 1) < 0`. These are ordering failures involving missing ordering methods and a rejected zero multiplicity in `__lt__`. **#29753** concerns constructor arguments to `OrdinalZero`, **#29473** LaTeX printing, **#29649** exponentiation and **#8668** the original arithmetic feature request.
* **#28903** reaches the same sine helper. I traced `sin(solveset(sin(x), x))` to line 43 with a `Union`. That report passes a set directly to sine and has no claim that it compares equal to a scalar. The exception site matches, but the ordinal equality methods never run. **#27788** reaches the helper through hyperbolic cosine with an unbound method. **#11124**, **#11600**, **#21392** and **#21951** mention missing `as_coefficient` on matrices, an array or a set in solver, complex-function or plotting code, without an ordinal comparison.
* **#7998** involves triangles, **#10675** rational versus floating-point values and **#26624** floats versus integers. None uses the ordinal conversions or hashes.

I searched issue text and comments in both local trackers for ordinal names, module paths, linked issue and PR numbers and the sine error or helper. I also searched titles for equality and hashing. I did not search discussions, external links or unmirrored review comments, rerun every historical error involving `as_coefficient`, or test other Python implementations, arbitrary subclasses or all possible integer values.
