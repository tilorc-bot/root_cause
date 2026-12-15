Three independent unit definitions account for all eight failures. SymPy's SI scale for the astronomical unit is 9 m short, its nautical mile counts only whole feet, and the names `torr` and `mmHg` refer to the same quantity. The first two errors affect two checks each. The alias accounts for the four pressure failures.

## How the scales reach the result

All paths below are relative to `sympy/physics/units/` at `3de2294ddce7`. In `util.py`, `convert_to` defaults to SI. Its nested `get_total_scale_factor` reads the scale of each quantity (lines 127–128), and the return expression applies the target scales (lines 135–138).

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

I called `_get_conversion_matrix_for_expr(source, [target], SI)` for the seven failing conversion pairs using bare units. Each gave `Matrix([[1]])`, so the coefficient for one source unit is its scale divided by the target scale. In each case that ratio reproduced the observed coefficient. I inspected the dimension system, SI and global scale maps, then ran the unchanged 13 checks in fresh Python processes with individual in-memory substitutions.

## Astronomical unit

**Checks** — `astronomical unit to meters`, `meters to astronomical units`.

At module initialization, `systems/si.py` lines 266–267 register the length and its SI scale.

```python
SI.set_quantity_dimension(astronomical_unit, length)
SI.set_quantity_scale_factor(astronomical_unit, 149597870691*meter)
```

I measured SI scales of 149597870691 for the astronomical unit and 1 for the meter. The reverse check therefore gives exactly 149597870700/149597870691 astronomical units, slightly above one. Substituting the IAU 2012 Resolution B2 length of 149597870700 m in the SI scale map made just these two failures pass.

## Nautical mile

**Checks** — `nautical mile to meters`, `nautical mile to feet`.

The module-level calls in `definitions/unit_definitions.py` lines 169–170 and 181–182 use `Quantity.set_global_relative_scale_factor`.

```python
ft = foot = feet = Quantity("foot", abbrev="ft")
ft.set_global_relative_scale_factor(Rational(3048, 10000), meter)
```

```python
nmi = nautical_mile = nautical_miles = Quantity("nautical_mile")
nmi.set_global_relative_scale_factor(6076, feet)
```

I found the pairs `(6076, foot)` and `(381/1250, meter)` in the global map. With no local override, `_QuantityMapper.get_quantity_scale_factor` in `dimensions.py` lines 111–113 follows both references.

```python
        if unit in self._quantity_scale_factors_global:
            mul_factor, other_unit = self._quantity_scale_factors_global[unit]
            return mul_factor*self.get_quantity_scale_factor(other_unit)
```

The exact product is 1157478/625 m (1851.9648 m). The international nautical mile of 1852 m spans 2315000/381 feet, about 6076.11549. Substituting that rational count while keeping the foot as reference cleared only these two failures. The foot and statute mile controls passed throughout.

## Torr and millimeter of mercury

**Checks** — `torr to pascals`, `torr per standard atmosphere`, `torr equals mmHg`, `torr to mmHg`.

At module scope in `definitions/unit_definitions.py` lines 326–329, a single constructor call binds both names.

```python
dHg0 = 13.5951  # approx value at 0 C
mmHg = torr = Quantity("mmHg")

atmosphere.set_global_relative_scale_factor(101325, pascal)
```

The SI initialization in `systems/si.py` lines 224 and 253 assigns the mercury column scale to that object.

```python
SI.set_quantity_scale_factor(acceleration_due_to_gravity, 9.80665*meter/second**2)
```

```python
SI.set_quantity_scale_factor(mmHg, dHg0 * acceleration_due_to_gravity * kilogram / meter**2)
```

I found `torr is mmHg` true even before conversion. Both names look up 133322.387415, against 1000 for a pascal and 101325000 for an atmosphere. This gives 13.5951 × 9.80665 = 133.322387415 Pa, the conventional mmHg value. It also gives 759.999891725611 of these units per atmosphere and a ratio of one between the names. By definition a torr is 101325/760 Pa, about 0.999999857534 mmHg.

As a diagnostic, I assigned the shared object the scale of 1/760 atmosphere. The pascal and atmosphere checks for torr passed, but equality and conversion to mmHg still failed, and the previously passing mmHg pressure check failed too. In a separate run I bound the public `torr` name to a fresh test quantity at 1/760 atmosphere before loading the checks. All four pressure failures disappeared and mmHg retained its value. Combining this experiment with both length substitutions gave 13 passes.

## Related issues

**#31275, V188 only.** In `tests/test_quantities.py`, `test_units` lines 249–252 measure light travel time in minutes.

```python
    t = (1*au / speed_of_light) / minute
    # TODO: need a better way to simplify expressions containing units:
    t = convert_to(convert_to(t, meter / minute), meter)
    assert t.simplify() == Rational(49865956897, 5995849160)
```

I verified `au is astronomical_unit` and ran this calculation and `test_units()` on master. The assertion passed. Multiplying the result by 299792458 m/s and 60 s/min recovers exactly 149597870691 m. With only the astronomical unit substitution, the result became 34154765/4106746 minutes and the test failed at line 252. The assertion encodes the same erroneous SI length.

I searched issue titles, bodies and comments in both tracker copies for unit names, aliases including `au` and `nmi`, numerical values and #30810. I also screened titles about units and scale factors. I excluded the following candidates.

- #28473 requests a data mile and mentions nautical miles for comparison and naming. It reports no failing nautical mile conversion. #22819 requests additional units such as the tonne.
- #31301 U9 mentions mmHg when discussing lost definitions in extended systems. These failures occur in SI itself. U8 concerns numeric factors inside compound references, whereas the nautical mile's reference is simply `foot`. U11 concerns competing dimension-system definitions. I found no dimension-system entry for any of the three affected quantities.
- #14734 and #23208 concern gram versus kilogram normalization. The common factor of 1000 cancels in the pressure ratios here.
- #6942 concerns the quart, #17264 concerns the reduced Planck constant, and #10742 requests a general CODATA update without identifying any of these three scales.
- #24281 concerns CGS resistance and #24407 concerns statvolts. #28077 and #26263 involve sums inside compound expressions. None of those examples uses the affected definitions.

I did not search discussions or external links, run the rejected reports, or check the other assertions in #31275 individually. I tested the default SI conversions on the specified master commit only, without running the full suite or comparing older releases.
