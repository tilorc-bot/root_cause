# Reproduction script for SymPy issue 31467: https://github.com/sympy/sympy/issues/31467
# provenance: model=gpt-6.3-astra reasoning_effort=high prompt_version=review-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
from sympy import Mod, Pow, symbols


def main():
    n = symbols("n", integer=True, positive=True)
    expr = Pow(2, Pow(2, 3, evaluate=False), evaluate=False)
    # Compute the dividend independently using Python integers.
    dividend = 2 ** (2 ** 3)
    try:
        result = Mod(expr, n)
        for modulus in (3, 8, 10, 257):
            expected = dividend % modulus
            actual = result.subs(n, modulus).doit()
            if actual != expected:
                print(f"BUG: n={modulus} gave {actual}, expected {expected}")
                return 1
    except Exception as e:
        print(f"BUG: exception {type(e).__name__}: {e}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
