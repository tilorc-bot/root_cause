from sympy.ntheory.modular import crt, crt1, crt2


def check(name, expected, func, *args, **kwargs):
    try:
        result = func(*args, **kwargs)
    except Exception as exc:
        if expected is ValueError and isinstance(exc, ValueError):
            print(f"OK [{name}]")
            return True
        detail = f"{type(exc).__name__}: {exc}".replace("\n", " ")
        print(f"BUG [{name}] exception: {detail[:500]}")
        return False

    if result == expected:
        print(f"OK [{name}]")
        return True
    wanted = "ValueError" if expected is ValueError else repr(expected)
    print(f"BUG [{name}] wrong-result: gave {result!r}, expected {wanted}")
    return False


def main():
    passed = True
    # Among 1, 3, 5 modulo 6, only 5 has residue 2 modulo 3.
    for case, m, v, expected in [
        ("extra modulus", [2, 3], [1], ValueError),
        ("extra residue", [2], [1, 2], ValueError),
        ("two pairs", [2, 3], [1, 2], (5, 6)),
        ("one pair", [2], [1], (1, 2)),
    ]:
        passed &= check(f"crt {case} default", expected, crt, m, v)
        for flag in (True, False):
            passed &= check(f"crt {case} check={flag}", expected, crt, m, v,
                            check=flag)
        passed &= check(f"crt2 {case}", expected, crt2, m, v, *crt1(m))

    passed &= check("crt no residues", ValueError, crt, [2], [])
    passed &= check("crt no moduli", ValueError, crt, [], [1])
    passed &= check("crt empty system", (0, 1), crt, [], [])

    # Use the default coprimality check for moduli with a common factor.
    passed &= check("crt noncoprime extra modulus", ValueError, crt, [2, 4], [1])
    passed &= check("crt noncoprime two pairs", (3, 4), crt, [2, 4], [1, 3])
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
