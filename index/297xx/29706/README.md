# 29706: Bessel function naming is confusing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29706](https://github.com/sympy/sympy/issues/29706) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2026-04-22 |
| **Updated** | 2026-04-26 |

## Body

There's currently a somewhat confusing mismatch between sympy's naming of Bessel functions, Spherical Bessel functions, and related functions, and scipy/Wolfram's naming.

For example, `scipy.jv()` is a Bessel function of the first kind, while `sympy.jn()` is a Spherical Bessel function of the first kind; `scipy.jn_zeros()` returns the zeros of a Bessel function of the first kind, while `sympy.jn_zeros()` returns the zeros of a Spherical Bessel function of the first kind. This can easily cause user confusion.

There's also the minor aesthetic annoyance of using `sympy.besselj` and `sympy.jn` side by side.

scipy (and Wolfram) adopt the convention of explicitly labeling the Spherical Bessel functions in the function name, and that would be useful for (at least my mental) compatibility in sympy as well.

- `sympy.besselj` is equivalent to `scipy.jv` and Wolfram `BesselJ`
- `sympy.jn` is equivalent to `scipy.spherical_jn` and Wolfram `SphericalBesselfJ`
- sympy does not have a direct equivalent to `scipy.jn_zeros` or Wolfram `BesselJZero`
- `sympy.jn_zeros` has no direct scipy or Wolfram equivalent

I haven't checked the other kinds of Bessel/Spherical Bessel function for equivalents or internal consistency.

I would vote for either adopting scipy or Wolfram style naming conventions throughout (admittedly, scipy's `jv`, `jn_zeros`  and `spherical_jn` convention isn't ideal either) with explicit labelling of the spherical versions of the functions.
