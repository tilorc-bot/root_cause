# 10928: Rational class improvements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10928](https://github.com/sympy/sympy/issues/10928) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2016-03-30 |
| **Updated** | 2019-03-19 |

## Body

- [x] Rational `+`,`-` Integer triggers a gcd call, but not needed.
- [x] Rational `*` Integer triggers a `gcd(Rational.q, Integer*Rational.p)` call, but only `gcd(Rational.q, Integer)` is needed. Similarly for `/`
- [ ] `Integer(gmpy2.mpz(10))` is not stored as a `mpz`, but as an `int` although `mpz` is a type in `SYMPY_INTS`

