from sympy import Quaternion, pi, sympify


def unit_axis(axis):
    # At zero angle every real unit vector represents the same rotation.
    x, y, z = map(sympify, axis)
    return (all(v.is_real is True for v in (x, y, z))
            and (x**2 + y**2 + z**2 - 1).is_zero is True)


failed = False


def check(name, compute, expected, matches=None):
    global failed
    try:
        actual = compute()
        passed = matches(actual) if matches is not None else actual == expected
        if passed:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


identity = Quaternion(1, 0, 0, 0)
point = (1, 2, 3)
check("identity angle", lambda: identity.to_axis_angle()[1], 0)
check("identity axis", lambda: identity.to_axis_angle()[0],
      "a real unit vector", unit_axis)
check("identity rotation via axis and angle",
      lambda: Quaternion.rotate_point(point, identity.to_axis_angle()), point)

# Changing the sign or scaling before normalization preserves the rotation.
check("negative identity axis", lambda: Quaternion(-1, 0, 0, 0).to_axis_angle()[0],
      "a real unit vector", unit_axis)
check("scaled identity axis", lambda: Quaternion(2, 0, 0, 0).to_axis_angle()[0],
      "a real unit vector", unit_axis)

# Normalizing (1, 0, 0, 1) gives equal cosine and sine of the half-angle.
check("quarter turn about z", lambda: Quaternion(1, 0, 0, 1).to_axis_angle(),
      ((0, 0, 1), pi/2))
half_turn = Quaternion(0, 0, 0, 1)
check("half turn about z via axis and angle",
      lambda: Quaternion.rotate_point(point, half_turn.to_axis_angle()), (-1, -2, 3))

raise SystemExit(int(failed))
