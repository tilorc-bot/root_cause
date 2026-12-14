# 30891: `expand()` of polynomial expressions: 3–12× faster via the polys ring, with identical results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30891](https://github.com/sympy/sympy/issues/30891) |
| **State** | open |
| **Labels** | `Performance`, `core`, `polys` |
| **Opened** | 2026-10-30 |
| **Updated** | 2026-10-30 |

## Body

`expand()` of a polynomial expression spends almost all of its time building and canonically sorting intermediate
`Mul`/`Add` objects, not on arithmetic. Expanding through `PolyRing` gives a result that is exactly the same (same
`srepr`), 3–5× faster with public API alone, and 7–12× faster if the result is built with one sort of the terms.

**Versions:** SymPy master `b422fa56f0` (2026-10-30, 1.15.0.dev) and SymPy 1.14.0, with the same results;
python-flint 0.9.0 (ground types `flint`), CPython 3.13.7, Linux x86-64. The numbers below are from master.

#### Measurements

Best of 3 runs, cache cleared before each:

| expression | `expand(e)` | `R(e).as_expr()` | ring + `_from_args` (below) |
|---|---:|---:|---:|
| `(1 + x + y + z)**20` (1771 terms) | 0.139 s | 0.045 s | 0.022 s |
| `(1 + x + y + z + w)**15 * (x - y)**5` (7300 terms) | 1.033 s | 0.206 s | 0.102 s |
| `(x/2 - 3*y + 1)**12 * (z + 1)**3` | 0.029 s | 0.009 s | 0.0035 s |
| `(1 - 2*x)**40` | 0.0070 s | 0.0026 s | 0.0006 s |

All three agree exactly: `srepr` of every result is the same as that of `expand(e)`.

For the 7300-term case, the ring arithmetic alone takes 0.014 s, and converting the expression into the ring
(`R(e)`) another 0.013 s. `as_expr()` takes 0.197 s, almost all of it building the result expression. For
comparison: python-flint `fmpz_mpoly` 0.0004 s, and symengine 0.010 s (measured with 1.14.0).

#### Profile of `expand((1 + x + y + z + w)**15 * (x - y)**5)`

(SymPy 1.14.0; cProfile, so about 4× slower than above)

```
   ncalls  tottime  cumtime  function
622428/279927  0.477  0.713  core/basic.py:366(compare)
    38426    0.408    2.090  core/mul.py:205(flatten)
 445645/9    0.401    4.103  core/expr.py:3619(_expand_hint)
    76852    0.240    0.603  core/mul.py:483(_gather)
 732764/1    0.220    4.104  core/cache.py:69(wrapper)
57223/56804  0.143    3.181  core/operations.py:62(__new__)
```

About half the time is `Mul.flatten` of intermediate products. Most of the rest is `Basic.compare`, called 620 000
times for the canonical sort of arguments in `Mul` and in the final `Add`. `Poly(e)` is no way around this: it
calls `expand` first and takes 1.09 s.

#### Prototype

```python
import sympy
from sympy import Add, Mul, Pow
from sympy.core.add import _addsort
from sympy.core.mul import _mulsort
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

def expand_via_ring(e):                      # public API only
    gens = sorted(e.free_symbols, key=sympy.default_sort_key)
    R, *_ = ring(gens, QQ)
    return R(e).as_expr()

def expand_via_ring_fast(e):                 # build the result with one sort of the factors and of the terms
    gens = sorted(e.free_symbols, key=sympy.default_sort_key)
    R, *_ = ring(gens, QQ)
    terms = []
    for monom, c in R(e).terms():
        c = QQ.to_sympy(c)
        factors = [g if k == 1 else Pow(g, k) for g, k in zip(gens, monom) if k]
        if not factors:
            terms.append(c)
            continue
        if c != 1:
            factors.insert(0, c)
        if len(factors) == 1:
            terms.append(factors[0])
            continue
        _mulsort(factors)
        terms.append(Mul._from_args(factors))
    _addsort(terms)
    return Add._from_args(terms)
```

The idea of the fast variant: a monomial in distinct symbols is already flat, so it needs neither `Mul.flatten`
nor hashing of intermediate products, only one `_mulsort` of a few factors. The sum needs one `_addsort`, since the
ring has already collected like terms.

#### Proposal

Use this path inside `expand` (in `Mul._eval_expand_mul` / `Pow._eval_expand_multinomial`, or as a pre-check in
`Expr.expand`) when the expression is a polynomial with rational coefficients in its generators:

- **Generators:** symbols. Other atoms (`sin(x)`, `sqrt(2)`, …) could become generators as well, after their
  arguments have been expanded (with `deep=True`), as long as their powers stay unchanged.
- **Coefficients:** integers and rationals; floats and other domains keep the current code.
- **Hints:** only the default `mul`/`multinomial` expansion; other hints keep the current path.

Related, but different: #23665 (a faster algorithm for powers of polynomials inside `Poly`) and #30546
(FLINT-backed multivariate polynomials). With either one, the ring arithmetic gets faster still. But as long as
`expand` builds the result term by term at the expression level, that is where the time goes.

Context: we ran into this in a project that runs Mathematica code in Python, where `Expand` was 100× slower with
sympy than with python-flint. There, building the result in canonical order straight from the exponent vectors
gave a 15× speedup.

