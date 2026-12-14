# 18271: simplify does not simplify complex numbers composed into real and imaginary part

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18271](https://github.com/sympy/sympy/issues/18271) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-01-09 |
| **Updated** | 2024-05-01 |

## Body

Currently simplify does not simplify complex numbers decomposed into real and imaginary part.
A simple example is to take a a complex number and subtract its real and imaginary part (*i). This should simplify to zero.

    import sympy
  
    z = sympy.symbols('z', complex=True)
    simple = sympy.simplify(z-(sympy.re(z)+sympy.I*sympy.im(z)))
    sympy.pprint(simple)
    simple2 = sympy.simplify(sympy.conjugate(z)-(sympy.re(z)-sympy.I*sympy.im(z)))
    sympy.pprint(simple2)

Another very cool feature for simplify would be to rewrite `sympy.re(z)+sympy.I*sympy.im(z)` to `z` whenever encountered in any expression.
