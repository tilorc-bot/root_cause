Three independent unit definitions account for all eight failures. SymPy registers the astronomical unit 9 m short, treats a whole number of feet as the exact nautical mile, and gives `torr` and `mmHg` the same quantity object.

## How the definitions reach the result

Paths below are relative to `sympy/physics/units/` at `3de2294ddc`. In `util.py`, `convert_to` defaults to SI. Its nested `get_total_scale_factor` combines products and powers and looks up each quantity (lines 121–129). The final calculation uses the target scales with the exponents determined from dimensions (lines 135–138).

```python
        elif isinstance(expr, Quantity):
            return unit_system.get_quantity_scale_factor(expr)
```

```python
    expr_scale_factor = get_total_scale_factor(expr)
    return expr_scale_factor * Mul.fromiter(
        (1/get_total_scale_factor(u)*u)**p for u, p in
        zip(target_units, depmat))
```

For a direct conversion between two units of the same dimension, the coefficient is the source scale divided by the target scale. I checked the maps used by `UnitSystem.get_quantity_scale_factor` (`unitsystem.py:87–91`). None of the three source quantities has a scale in the dimension system, so lookup reaches `_QuantityMapper.get_quantity_scale_factor` in `dimensions.py:109–113`.

```python
        if unit in self._quantity_scale_factors:
            return self._quantity_scale_factors[unit]
        if unit in self._quantity_scale_factors_global:
            mul_factor, other_unit = self._quantity_scale_factors_global[unit]
            return mul_factor*self.get_quantity_scale_factor(other_unit)
```

I ran the recorded script on master, then repeated it in fresh Python processes with one in-memory substitution per run. The baseline had eight failures and four passing controls. The experiments below left the other groups unchanged.

## Astronomical unit

Both `astronomical_unit` failures, **meters** and **light travel time in seconds**, follow from the module-level SI registration in `systems/si.py:266–267`.

```python
SI.set_quantity_dimension(astronomical_unit, length)
SI.set_quantity_scale_factor(astronomical_unit, 149597870691*meter)
```

I measured `SI.get_quantity_scale_factor(au)` as the exact integer `149597870691` and the speed of light scale as `299792458`. Their quotient is exactly the observed number of seconds. Substituting the IAU 2012 Resolution B2 distance of 149597870700 m with `SI.set_quantity_scale_factor` made both checks pass. The lightyear control passed in both runs.

## Nautical mile

The `nautical_mile` failures, **meters** and **international feet**, come from the module-level calls to `Quantity.set_global_relative_scale_factor` in `definitions/unit_definitions.py:169–170,181–182`.

```python
ft = foot = feet = Quantity("foot", abbrev="ft")
ft.set_global_relative_scale_factor(Rational(3048, 10000), meter)
```

```python
nmi = nautical_mile = nautical_miles = Quantity("nautical_mile")
nmi.set_global_relative_scale_factor(6076, feet)
```

I read back the global entries `(6076, foot)` and `(381/1250, meter)`. Their product gives exactly `1157478/625` m, short by 0.0352 m. The international nautical mile of 1852 m spans `2315000/381` feet, about 6076.1155. Keeping the foot as reference and substituting just that rational multiplier made both checks pass. The statute mile control also uses the foot and passed throughout.

## Torr

All four failing `torr` checks (**pascals**, **760 torr in atmospheres**, **equality with mmHg**, **conversion to mmHg**) start with a single object in `definitions/unit_definitions.py:326–329`.

```python
dHg0 = 13.5951  # approx value at 0 C
mmHg = torr = Quantity("mmHg")

atmosphere.set_global_relative_scale_factor(101325, pascal)
```

The module-level SI registrations in `systems/si.py:224,253` give that object the pressure of a millimeter of mercury under standard gravity.

```python
SI.set_quantity_scale_factor(acceleration_due_to_gravity, 9.80665*meter/second**2)
SI.set_quantity_scale_factor(mmHg, dHg0 * acceleration_due_to_gravity * kilogram / meter**2)
```

I found `torr is mmHg` true. Equality follows before conversion, and converting between them divides the same scale by itself. The measured SI scales for both names, the pascal and the atmosphere were respectively `133322.387415`, `1000` and `101325000`. This gives `13.5951 * 9.80665 = 133.322387415` Pa per torr and about 1.00000014246632 atm for 760 torr.

- With the mercury product evaluated as an exact rational in the shared scale, 760 torr still gave `24125003437/24125000000` atm. All four failures survived removal of floating-point rounding.
- With the shared scale set to one atmosphere divided by 760, the first two checks passed, but the two names still compared equal and converted one-to-one. The previously passing mmHg pressure check failed.
- With only the public `torr` binding replaced for the experiment by a fresh test quantity scaled to 1/760 atmosphere, all six pressure checks passed, including the mmHg and atmosphere controls.

I tested default SI conversions and the individual `test_units` function. I did not run the full suite, test other unit systems or investigate the historical origin of the constants.

## Related issues

**#31275, V188 is a duplicate of the astronomical-unit claim.** I ran the expression from `tests/test_quantities.py:248–252` and called `test_units()` directly.

```python
t = (1*au / speed_of_light) / minute
t = convert_to(convert_to(t, meter / minute), meter)
assert t.simplify() == Rational(49865956897, 5995849160)
```

The test passed on master. Multiplying its result by 60 and 299792458 recovers exactly 149597870691 m. With only the AU substitution above, the result became `34154765/4106746` minutes and the assertion failed at line 252. V188 identifies the same wrong AU distance and tests the same light travel time as the seconds check, expressed in minutes. The assertion records that error. This classification covers only V188.

I searched the local SymPy and mpmath issues and comments for the unit names, aliases, distinctive numerical factors and fractions, and references to #30810. I also reviewed SymPy units issue titles and looked for related pressure and distance conversions. I excluded the following candidates.

- **#28473** requests a data mile and mentions `nmi` as a naming example. **#28478** concerns flight levels in hundreds of feet. Neither reports a nautical mile conversion error.
- **#28781** asks for round-trip tests. I converted both the AU and nautical mile to meters and back. Both returned the original unit because the same erroneous scale cancels.
- **#21005** concerns floating-point input. I reproduced the last-digit discrepancy with `3.14*cm` and saw it disappear with a rational input. All three discrepancies here persist in exact arithmetic.
- **#31301 U8** loses a coefficient inside a composite reference. I got `day` with the pair `(1, 14*day)` and `14*day` with `(14, day)`. The nautical mile uses the latter form and retains all 6076 feet. **U9** concerns definitions lost when extending SI, and **U11** concerns dimension-system overrides. These conversions use SI directly and the three lookups have no such overrides.
- **#10742** requests a CODATA update without identifying any of these definitions. **#6942** concerns a separate quart factor. **#24281** concerns CGS resistance. None implicates these registrations.
- **#20515**, **#20530** and **#23022** use atmospheres in Pint calculations, a solver timeout and dimensional analysis respectively. None uses the torr conversion.
- **#21802** concerns test order. The failures here reproduce in a fresh process. **#26263**, **#27706** and **#28077** involve extra unit factors in expressions containing sums. The errors here already occur on single quantities.

I did not search discussions, external links or attachments, or run every unrelated example in the two umbrella issues. Pull requests were excluded from the issue matches.
