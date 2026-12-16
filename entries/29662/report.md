`Ordinal` and `OmegaPower` convert integers to ordinal objects for equality, but hash their own structural tuples. Each class independently violates Python's requirement that equal objects have equal hashes.

## Where the comparisons and hashes diverge

### Ordinal

The four failing `Ordinal` checks compare against Python 0, 1 and 5 and SymPy `Integer(5)`. In `sympy/sets/ordinals.py` lines 124–139, `Ordinal.convert`, `__eq__` and `__hash__` take these paths.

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

def __hash__(self) -> int:
    return hash(self.args)
```

Here `terms` returns `self.args` (lines 94–96). Both sides of the comparison therefore have identical terms after conversion. The original integer remains the right operand for hashing. For positive inputs the ordinal hashes a **one-element tuple** containing an `OmegaPower`. For zero, `OrdinalZero` inherits these methods and has no terms (lines 296–302), so its hash is `hash(())`.

### OmegaPower

The three failing `OmegaPower` checks compare against Python 1 and 5 and SymPy `Integer(5)`. In the same file, lines 35–43 read

```python
def __eq__(self, other: object) -> bool:
    if not isinstance(other, OmegaPower):
        if not isinstance(other, (Integer, int)):
            return NotImplemented
        other = OmegaPower(0, other)
    return self.args == other.args

def __hash__(self) -> int:
    return Basic.__hash__(self)
```

`OmegaPower.__new__` (lines 16–25) stores the zero exponent as `ord0` and the multiplicity as an `Integer`. In `sympy/core/basic.py`, `Basic.__hash__` computes and caches the hash (lines 349–353).

```python
h = self._mhash
if h is None:
    h = hash((type(self).__name__,) + self._hashable_content())
    self._mhash = h
return h
```

The inherited `Basic._hashable_content` ends with `return self._args` (line 363). That makes the hash input `('OmegaPower', ord0, Integer(n))`. On the integer side, `Integer.__hash__` in `sympy/core/numbers.py` lines 2125–2126 uses `return hash(self.p)`, giving the same hash as Python's `n`.

## Experimental evidence

I used CPython 3.13.18 with `PYTHONHASHSEED=0` on SymPy `3de2294ddc`. I traced the methods with `sys.settrace` and inspected the local `other` on return from each equality call. In all seven failures the outer comparison returned true with the integer converted to the left operand's type. I separately computed the tuple hashes described above. Each matched the observed left hash. In every case `right in {left}` was false.

| Left operand | Observed hash | Equal integer's hash |
|---|---:|---:|
| `Ordinal.convert(0)` | 5740354900026072187 | 0 |
| `Ordinal.convert(1)` | 4106519093805975124 | 1 |
| `Ordinal.convert(5)` | -3941054104059586759 | 5 |
| `OmegaPower(0, 1)` | -7948844950581378722 | 1 |
| `OmegaPower(0, 5)` | -9118068879307142732 | 5 |

To isolate the outer tuple's effect, I temporarily mocked `OmegaPower.__hash__` to return 5 in the running process. The power then matched the integer's hash, while `hash(Ordinal.convert(5))` became `hash((5,))`, or -7813438383599366905. Repeating with 17 gave `hash((17,))`. Zero's hash stayed unchanged. Thus the ordinal failure persists even when the nested term hashes exactly like the integer.

I also checked equality explicitly for all four controls. Each pair compared equal and had matching hashes. I did not test arbitrary coefficients, other numeric types or other Python implementations.

## Related issues

**#31086 duplicates the finite ordinal hash complaint in part.** Comments 6883040707 and 6883469312 report different hashes for equal finite ordinals and integers. I compared `ord0` with both `0` and `Integer(0)`, and `Ordinal.convert(5)` with both forms of 5. With the ordinal on the left, all four comparisons succeeded and all four hash comparisons failed through the same conversion and tuple hashing above. The broader design question remains separate. In particular, reversing the operands with a SymPy `Integer` gave false even without hashing.

I excluded the following candidates.

- **#31288 F10** also involves `Ordinal.__hash__`. I ran `omega == 1 + omega`, hash equality and `len({omega, 1 + omega})` on its cited commit `2542c76f56` and on master. The results were `(True, False, 2)` and `(True, True, 1)`, respectively. The old `OrdinalOmega` had empty `args` but nonempty `terms`. Both operands were ordinals. The two comparisons with integer 5 from #29662 failed the hash contract on both revisions.
- **#29691** cites this issue, but its `class Foo(Ordinal): pass` example compares two objects with empty terms. I found `Foo() == Ordinal()` true and both hashes equal to `hash(())`. No integer conversion occurs.
- **#14752** questions custom equality in general without identifying an integer hash failure.
- **#31457** produced `TypeError` for both reported ordering comparisons, `>=` between powers and `<` against zero. Neither comparison uses the equality and hash pair.
- **#29753** concerns construction of `OrdinalZero` with nonempty arguments. That call raised `TypeError` on master before any comparison.
- **#7998** concerns triangle vertex order and **#26624** concerns float and integer equality. Neither uses the ordinal methods.

I searched issue titles, bodies and comments in both tracker copies for ordinal class and module names, `ord0`, issue references and combinations of ordinal or omega terms with hashing and container keywords. I excluded pull requests and discussions from the issue search. I did not check reports that describe container failures without identifying the ordinal objects involved, or reproduce historical versions of the unrelated geometry and float cases.
