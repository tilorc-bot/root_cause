# 11579: special functions meta issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11579](https://github.com/sympy/sympy/issues/11579) |
| **State** | open |
| **Labels** | `external`, `functions` |
| **Opened** | 2016-09-04 |
| **Updated** | 2019-03-13 |

## Body

When fixing Sage's interface to SymPy the following special functions were missing in SymPy:
- [ ] airy_ai_general*
- [ ] airy_bi_general*
- [ ] struve_H
- [ ] struve_L
- [ ] spherical_hankel1
- [ ] spherical_hankel2
- [ ] hypergeometric_M
- [ ] hypergeometric_U
- [ ] Jacobi
- [ ] InverseJacobi
- [ ] JacobiAmplitude
- [ ] prime_pi(symbolic)
- [ ] elliptic_eu
- [ ] zetaderiv*
- [ ] dickman_rho

*The 3 derivative functions above could be emulated in Sage via SymPy diff(...) but you might want to have them explicitly.

Ref.: https://trac.sagemath.org/ticket/21406

