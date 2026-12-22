`FiniteExtension` takes "the ground domain is a field" to mean "every nonzero element of the extension is invertible". That is false when the modulus is reducible. `is_unit` and `%` act on the assumption without looking at the modulus; `/` computes the inverse, so it notices.

## What goes wrong

An element `a` of `F[x]/(m)`, with `F` a field, is invertible exactly when `gcd(a, m) = 1`. If `m` is irreducible, that holds for every nonzero `a`. For `m = x**2 - 1` and `a = x - 1` the gcd is `x - 1`, so `a` is a zero divisor.

All the code is in `sympy/polys/agca/extensions.py`. `MonogenicFiniteExtension.__init__` sets the flag from the ground domain alone (lines 290-291):

```python
        # XXX: It might be necessary to check mod.is_irreducible here
        self.is_Field = self.domain.is_Field
```

Two places then use the flag as proof that a nonzero element is invertible. Each one makes one check fail.

**`is_unit(x - 1) modulo x**2 - 1`**: `MonogenicFiniteExtension.is_unit` (line 358) only tests for zero:

```python
        if self.is_Field:
            return bool(a)
```

**`1 % (x - 1) modulo x**2 - 1`**: `ExtensionElement.__mod__` (line 150) calls only `_divcheck` and then returns zero:

```python
        try:
            g._divcheck()
        except NotInvertible:
            raise ZeroDivisionError(f"{f} % {g}")

        # Division where defined is always exact so there is no remainder
        return f.ext.zero
```

`_divcheck` (line 89) accepts every nonzero element when the flag is set:

```python
        if not f:
            raise NotInvertible('Zero divisor')
        elif f.ext.is_Field:
            return True
```

The comment in `__mod__` is right that a defined division is exact, but nothing there establishes that this division is defined.

`/` is correct because `__truediv__` calls `inverse()`. That also passes `_divcheck`, but then runs `f.rep.invert(f.ext.mod)`, which raises `NotInvertible`.

The assumption was deliberate. The message of commit e5ac6ae8ba (December 2020, #20631) says the extension "is assumed" to be a field "although this might not hold if the quotient polynomial is not irreducible (this is not checked)". That commit added `_divcheck` and the flag; bb359a956c, in the same work, added `is_unit`. `test_FiniteExtension_division_ring` asserts `is_Field is True` for `x**2 - 1` over `QQ`. It tests `%` by zero, one and `x`, never by a zero divisor.

## How I know

**Call trace** for `a = x - 1` modulo `x**2 - 1` over `QQ`:

| Operation | Calls among `_divcheck` and `inverse` | Result |
|---|---|---|
| `K.is_unit(a)` | none | `True` |
| `K.one % a` | `_divcheck` | `0` |
| `K.one / a` | `inverse`, `_divcheck` | `ZeroDivisionError` |

Called directly, `a._divcheck()` returns `True`, while `a.rep.invert(K.mod)` raises `NotInvertible: zero divisor`.

**Runtime patches**, each run against `repro.py`. These are probes to separate the causes, not proposed fixes.

| Patch | `is_unit` check | `%` check | Controls |
|---|---|---|---|
| none | BUG | BUG | OK |
| `is_unit` tries `inverse()` | OK | BUG | OK |
| `_divcheck` also tries the inversion | BUG | OK | OK |
| both of these | OK | OK | OK |
| `is_Field` also requires an irreducible modulus | OK | OK | `1/(x - 1)` fails with `NotImplementedError` |

So the two places fail independently, and the flag is what they have in common. The last row shows that the flag also selects the working inversion code. In a separate run with `is_Field` set to `False` by hand, even `1/x` modulo `x**2 - 1` raised `NotImplementedError`, although `x` is its own inverse. In that run `is_unit` returned `None` for `x - 1` and also for the unit `x`, so the OK in the last row's `is_unit` column means "not `True`", not a computed answer.

**All nine monic quadratic moduli over `GF(3)`**, all 81 elements, with the units found by brute-force multiplication:

| Elements | Count | `is_unit` | `1 % a` | `1 / a` |
|---|---|---|---|---|
| units, any modulus | 54 | `True` | `0` | works |
| zero | 9 | `False` | raises | raises |
| nonzero zero divisors (reducible moduli only) | 18 | `True`, wrong | `0`, wrong | raises, correct |

The errors are exactly the nonzero zero divisors.

**Other moduli and ground domains.** The same two wrong results appear for:

- `x` modulo `x**2` over `QQ`;
- `x - 1` modulo `x**2 - 1` over `GF(5)` and over `QQ(y)`;
- `y - x` in `QQ[x]/(x**2 - 2)[y]/(y**2 - 2)`. Here `y**2 - 2` is irreducible over `QQ` but not over the ground extension.

Over `ZZ`, where the flag is `False`, `is_unit(x - 1)` returns `None` and `%` raises `NotImplementedError`, so neither wrong result appears.

## What I did not check

- Whether callers are affected. `ring_series.py`, `polys/series` and `PowerSeriesRing` call `domain.is_unit`; I did not run them over such an extension.
- Other code that branches on `is_Field`, such as dense polynomial division or `DomainMatrix`, with a reducible modulus.
- Older releases. The commits come from `git log -S`; I did not run the old code.
- The python-flint and gmpy2 ground types.
- The missing methods in the issue (`gcd`, `lcm`, `div` and others). Triage classed them as missing features, and they have no failing check.

## Related issues

No other issue I found reports this bug or comes from this code, so `cause.json` has no candidates. Considered and rejected:

- **#31289, item O12**: `GF(9).is_unit(3)` was `True`. This is the closest match: a zero divisor called a unit by `bool(a)`. But that was `Field.is_unit` inherited by `FiniteField`, whose `is_Field` was already correctly `False`. f5197e572d fixed it in `finitefield.py`, and this issue still fails with that commit present.
- **#31289, item O15**: `FiniteExtension.unify(ZZ_I)` failed because Gaussian domains lacked `drop`. It has nothing to do with invertibility.
- **#20582**: an eigenvalue issue. Its comments ask whether a reducible modulus should count as a field, using `K(x - 1) ** -1` modulo `x**2 - 1`. That is the history of the assumption, not a report of this failure.
- **#13886** and **#9544**: `FiniteField(n)` for composite `n`, and general finite fields. A similar theme (a ring called a field) in another class.
- **#28195**: its comments report that `FiniteExtension.exquo` failed on valid divisions. That is the opposite symptom in another method; #28468 addressed it.
- **#18874**: a `NotInvertible` error because `primitive_element` returned a reducible polynomial. The fault is in computing the polynomial, not in `FiniteExtension`.
- **#30158**: `Poly.invert` rejects an invertible element over a fraction field, because of normalisation there.
- **#21104**, **#20608**, **#24347**, **#28212**, **#28606**: they use or suggest `FiniteExtension`. The passages mentioning it do not report wrong `is_unit` or `%` results.

**How I searched.** I searched the text of every SymPy issue and pull request for `FiniteExtension`, `ExtensionElement`, `is_unit`, `is_Field`, `QuotientRing`, "zero divisor" and `NotInvertible`, and picked from the list of hits by title and count. A second pattern search, for wording about reducible moduli and quotient rings, also covered mpmath and the discussions. I read matching passages, not every hit in full.

**Not searched.** Pull request #30194, which the issue links to, is an empty file in the tracker copy. I did not look at GitHub itself, or for reports that describe the symptom in other words.
