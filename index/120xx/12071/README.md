# 12071: Infinite loop in Groebner bases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12071](https://github.com/sympy/sympy/issues/12071) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-01-20 |
| **Updated** | 2019-03-13 |

## Body

While trying to use Groebner bases, the following code seems to enter an infinite loop:

    from sympy import *

    a, b, c, d, e, f, g = symbols('a, b, c, d, e, f, g')
    h, i, j, k, l, m, n = symbols('h, i, j, k, l, m, n')
    x, y = symbols('x, y')

    u = a*x**3 + b*y**3 + c*x**2 + d*y**2 + e*x + f*y + g
    v = h*x**3 + i*y**3 + j*x**2 + k*y**2 + l*x + m*y + n

    print(groebner([u, v], x, y))

I'm using SymPy 1.0 and the stack trace is:

    function groebner in polytools.py at line 6483
      return GroebnerBasis(F, *gens, **args)
    function __new__ in polytools.py at line 6523
      G = _groebner(polys, ring, method=opt.method)
    function groebner in groebnertools.py at line 45
      G = _groebner(seq, ring)
    function _buchberger in groebnertools.py at line 238
      ht = normal(h, G1)
    function normal in groebnertools.py at line 104
      h = g.rem([ f[j] for j in J ])
    function rem in rings.py at line 1464
      c1 = get(m1, zero) - c*cg
    function __sub__ in fields.py at line 411
      return f.new(f.numer*g.denom - f.denom*g.numer, f.denom*g.denom)
    function new in fields.py at line 259
      return f.raw_new(*numer.cancel(denom))
    function cancel in rings.py at line 2186
      _, p, q = f.cofactors(g)
    function cofactors in rings.py at line 2102
      h, cff, cfg = f._gcd(g)
    function _gcd in rings.py at line 2135
      return f._gcd_ZZ(g)
    function _gcd_ZZ in rings.py at line 2140
      return heugcd(f, g)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 82
      h, cff, cfg = heugcd(ff, gg)
    function heugcd in heuristicgcd.py at line 63
      gcd, f, g = f.extract_ground(g)
    function extract_ground in rings.py at line 2000
      fc = f.content()
    function content in rings.py at line 1907
      cont = gcd(cont, coeff)
    function gcd in pythonintegerring.py at line 78
      return python_gcd(a, b)
    function igcd in numbers.py at line 170
      a, b = b, a % b
    KeyboardInterrupt
