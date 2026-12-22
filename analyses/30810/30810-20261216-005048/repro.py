from sympy import Rational
from sympy.physics.units import (
    astronomical_unit, atmosphere, au, convert_to, foot, lightyear, meter,
    mile, mmHg, nautical_mile, nmi, pascal, second, speed_of_light, torr,
)


failed = False


def check(name, compute, expected, *, approximate=False):
    global failed
    try:
        actual = compute()
        if approximate:
            # Conversions involving mmHg use floating-point arithmetic.
            matches = abs(actual / expected - 1) < 1e-13
        else:
            matches = actual == expected
        if matches:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    failed = True
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")


# IAU 2012 Resolution B2. Light travels 299792458 m per second.
au_m = 149597870700
c = 299792458
check("astronomical_unit: meters",
      lambda: convert_to(astronomical_unit, meter), au_m * meter)
check("astronomical_unit: light travel time in seconds",
      lambda: convert_to(au / speed_of_light, second), Rational(au_m, c) * second)
check("astronomical_unit: lightyear in meters",
      lambda: convert_to(lightyear, meter), c * Rational("365.25") * 86400 * meter)

# The international nautical mile is 1852 m and the international foot is 0.3048 m.
foot_m = Rational("0.3048")
check("nautical_mile: meters",
      lambda: convert_to(nautical_mile, meter), 1852 * meter)
check("nautical_mile: international feet",
      lambda: convert_to(nmi, foot), 1852 / foot_m * foot)
check("nautical_mile: statute mile in meters",
      lambda: convert_to(mile, meter), 5280 * foot_m * meter)

# One torr is 1/760 atm. Conventional mmHg uses pressure = density * g * height.
torr_pa = Rational(101325, 760)
mmhg_pa = Rational("13595.1") * Rational("9.80665") / 1000
check("torr: pascals", lambda: convert_to(torr, pascal), torr_pa * pascal)
check("torr: 760 torr in atmospheres",
      lambda: convert_to(760 * torr, atmosphere), atmosphere)
check("torr: equality with mmHg", lambda: torr == mmHg, False)
check("torr: conversion to mmHg",
      lambda: convert_to(torr, mmHg), torr_pa / mmhg_pa * mmHg, approximate=True)
check("torr: conventional mmHg in pascals",
      lambda: convert_to(mmHg, pascal), mmhg_pa * pascal, approximate=True)
check("torr: standard atmosphere in pascals",
      lambda: convert_to(atmosphere, pascal), 101325 * pascal)

raise SystemExit(int(failed))
