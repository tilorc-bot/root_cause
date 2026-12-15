"""Check exact length and pressure conversions for SymPy issue 30810."""

from math import isclose

from sympy import Rational
from sympy.physics.units import (
    astronomical_unit, atmosphere, convert_to, foot, lightyear, meter, mile,
    mmHg, nautical_mile, pascal, torr,
)


def check(name, compute, expected, *, approximate=False):
    try:
        actual = compute()
        if approximate:
            # Only conversions involving the floating-point mmHg use tolerance.
            matches = isclose(float(actual / expected), 1.0, rel_tol=1e-13)
        else:
            matches = actual == expected
        if matches:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")
    return False


def main():
    au_m = 149_597_870_700  # IAU 2012 Resolution B2
    nmi_m = 1852  # International nautical mile
    foot_m = Rational(3048, 10000)
    julian_year_s = Rational(36525, 100) * 86400
    atm_pa = 101_325
    torr_pa = Rational(atm_pa, 760)
    # Conventional mercury density (kg/m^3) times standard gravity times 1 mm.
    mmhg_pa = Rational("13595.1") * Rational("9.80665") / 1000

    results = [
        check("astronomical unit to meters",
              lambda: convert_to(astronomical_unit, meter), au_m * meter),
        check("meters to astronomical units",
              lambda: convert_to(au_m * meter, astronomical_unit), astronomical_unit),
        check("light year to meters",
              lambda: convert_to(lightyear, meter), 299_792_458 * julian_year_s * meter),
        check("nautical mile to meters",
              lambda: convert_to(nautical_mile, meter), nmi_m * meter),
        check("nautical mile to feet",
              lambda: convert_to(nautical_mile, foot), nmi_m / foot_m * foot),
        check("foot to meters",
              lambda: convert_to(foot, meter), foot_m * meter),
        check("statute mile to meters",
              lambda: convert_to(mile, meter), 5280 * foot_m * meter),
        check("torr to pascals",
              lambda: convert_to(torr, pascal), torr_pa * pascal),
        check("torr per standard atmosphere",
              lambda: convert_to(atmosphere, torr) / torr, 760),
        check("atmosphere to pascals",
              lambda: convert_to(atmosphere, pascal), atm_pa * pascal),
        check("torr equals mmHg", lambda: torr == mmHg, False),
        check("mmHg to pascals",
              lambda: convert_to(mmHg, pascal), mmhg_pa * pascal, approximate=True),
        check("torr to mmHg",
              lambda: convert_to(torr, mmHg), torr_pa / mmhg_pa * mmHg, approximate=True),
    ]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
