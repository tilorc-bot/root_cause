# SymPy #31425 — InnerProduct names the valid ket in a bra error

Both failing checks, `string as bra` and `ket as bra`, have one cause.
In `sympy/physics/quantum/innerproduct.py`, `InnerProduct.__new__(cls, bra, ket)`
checks the operands in this order (lines 79–83 at `3de2294ddce7`):

```python
        if not isinstance(ket, KetBase):
            raise TypeError('KetBase subclass expected, got: %r' % ket)
        if not isinstance(bra, BraBase):
            raise TypeError('BraBase subclass expected, got: %r' % ket)
        obj = Expr.__new__(cls, bra, ket)
```

The ket has already passed validation when execution reaches line 81.
The test there correctly rejects the first argument. Line 82 then supplies
`ket` to `%r`, so the value after `got:` is the representation of the
second argument. This explains why the exception type and the required
base class are correct while the reported value is wrong.

## Verification

I ran the five checks against the clean master tree and traced line events
in `InnerProduct.__new__` with `sys.settrace` on the same inputs.

- With `Ket("valid-ket")` on the right, both `"invalid-bra"` and
  `Ket("left")` on the left reached lines 79, 81 and 82. Both raised
  `TypeError: BraBase subclass expected, got: |valid-ket>`. Keeping
  `"invalid-bra"` fixed and changing only the ket to `Ket("other")`
  changed the reported value to `|other>`.
- To observe formatting directly, I used two instances of a `Ket` subclass
  whose `__repr__` logged its label and returned `PROBE(label)`. With
  labels `first` and `second` in that order, only `second` was logged,
  immediately after line 82, and the message ended in `PROBE(second)`.
  Swapping the instances logged only `first` and produced `PROBE(first)`.
- Both invalid-ket controls stopped at line 80 and identified the offending
  argument correctly. The valid pair reached lines 83–84 and preserved
  both operands.

I checked construction and diagnostics on this commit only. I did not
test older releases, run the full quantum suite or investigate evaluation
of constructed inner products.

## Related issues

I found no other issue with evidence of the same cause. I searched the
SymPy and mpmath issue text and comments for `InnerProduct`, `BraBase`,
`KetBase`, the two error strings, references to #31425 and mentions of
bras or kets alongside quantum or error terminology. The closest matches
were the following.

- **#27703** quotes line 82's expression as traceback context. I traced
  the reported tensor product multiplication with `Ket("1") - 2*Ket("2")`
  in the right tensor. It stopped at line 80 and correctly named the sum
  `|1> - 2*|2>` in a `KetBase` error. The bra check never ran.
- **#19540** asks for tensor products as operands. I ran its
  `InnerProduct(Dagger(lh), rh)` example with orthogonal kets. Line 80
  reported the right tensor product `(|1> + |2>)x(|1> - |2>)` before
  testing the bra.
- **#8262** reports a similar `KetBase` error for a scaled ket in
  `OuterProduct`. On master, `OuterProduct(2*Ket('a'), Bra('a'))` returned
  `2*|a><a|` without entering `InnerProduct.__new__`.
- **#23820** mentions `KetBase` in connection with a symbolic sum of spin
  states. Its text concerns the norm of that sum and gives no evidence of
  a misidentified bra. **#17665** concerns products remaining as `Mul`,
  and **#27700** concerns substitution around an `OuterProduct`. Neither
  reports a bra validation error.

I reviewed the last three by text only. I did not inspect external images,
search discussions or replay every quantum example. The other direct
matches for the bra error string, #27782 and #31426, are pull requests.
