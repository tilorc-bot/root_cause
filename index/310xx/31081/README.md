# 31081: Avoidable non-deterministic exponential blowup in multivariate factor(): dmp_zz_wang lifts with unlucky random evaluation points

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31081](https://github.com/sympy/sympy/issues/31081) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2026-11-13 |
| **Updated** | 2026-11-18 |

## Body

Factoring a particular irreducible polynomial in 5 variables normally takes a few milliseconds, but for some random seeds it takes minutes. The time is spent in `dmp_zz_wang_hensel_lifting`, lifting a factorization that does not exist.

### Reproducer

```python
import sys
import time

from sympy import ZZ, Poly, symbols
from sympy.polys.factortools import dmp_zz_wang

x0, x1, x2, x3, x4 = symbols('x0:5')
p = (9*x0**8 - 6*x0**7*x2 - 15*x0**6*x1**2*x4**2 + 24*x0**6*x1**2
     + 10*x0**5*x1**2*x2*x4**2 - 10*x0**5*x1**2*x2 + 7*x0**4*x1**4*x3**4
     - 4*x0**4*x1**4*x4**4 - 7*x0**4*x1**4*x4**2 + 11*x0**4*x1**4
     - 2*x0**3*x1**4*x2*x3**4 + 5*x0**2*x1**6*x3**4*x4**2 + 2*x0**2*x1**6*x3**4
     - 2*x0**2*x1**6*x4**6 + 2*x0**2*x1**6*x4**4 + 2*x0**2*x1**6*x4**2
     - 2*x0**2*x1**6 + 2*x0*x1**6*x2*x3**6 + 5*x1**8*x3**4*x4**2
     - 5*x1**8*x3**4 - 2*x1**8*x4**6 + 6*x1**8*x4**4 - 6*x1**8*x4**2
     + 2*x1**8)
f = Poly(p, x0, x1, x2, x3, x4).rep.to_list()

for seed in range(20):
    start = time.time()
    dmp_zz_wang(f, 4, ZZ, seed=seed)
    print('%02d: %.3f seconds' % (seed, time.time() - start))
```

Output (stopped after 90 seconds on the slow seeds):

```
00: 0.003 seconds
01: 0.002 seconds
02: 0.002 seconds
03: 0.006 seconds
04: 0.002 seconds
05: > 90 seconds
06: 0.001 seconds
07: > 90 seconds
08: 0.003 seconds
09: 0.003 seconds
10: 0.001 seconds
11: 0.004 seconds
12: 0.004 seconds
13: 0.005 seconds
14: 0.006 seconds
15: 0.007 seconds
16: 0.004 seconds
17: 0.004 seconds
18: 0.001 seconds
19: 0.002 seconds
```

18 of the first 20 seeds take under 10 ms; seeds 5 and 7 did not finish within 90 seconds. `p` is irreducible, and `factor_list(p)` usually returns `(1, [(p, 1)])` in about 16 ms.

### Effect on `simplify`

This is not only a problem when calling `dmp_zz_wang` directly. The evaluation points come from `sympy.core.random.rng`, which is seeded from OS entropy at import, so ordinary calls draw a different seed in every process. The polynomial above is what `trigsimp` passes to `factor` while simplifying one component of the Riemann tensor of the Kerr metric. For that component, `simplify` takes the following times, with `sympy.core.random.rng.seed(n)` set first (the times are the same under different `PYTHONHASHSEED` values, so hash ordering is not involved):

| `rng` seed | `simplify` time |
|---|---|
| 1, 3, 4 | 4.3 s |
| 2 | 123.6 s |
| 0 | 230 s |

In the 123.6 s run, a single `dmp_zz_wang` call (this polynomial) accounts for 115.5 s, out of 126 calls made by `simplify`. Every stack sample of a slow run is in:

```
simplify -> trigsimp -> futrig -> bottom_up -> _futrig -> factor -> dmp_zz_factor
  -> dmp_zz_wang -> dmp_zz_wang_hensel_lifting -> dmp_expand -> dmp_mul
```

Another component of the same tensor ran for over 30 minutes on one draw. In practice the same script can finish in seconds on one run and appear to hang on the next.

### How this was found

Computing the curvature of the Kerr (rotating black hole) metric: the Christoffel symbols and then the Riemann tensor, simplifying each component, which is how general relativity packages built on SymPy (such as EinsteinPy) do it. The whole computation did not finish within an hour. Timing the Riemann components one at a time showed that the same component sometimes simplifies in seconds and sometimes runs for minutes, depending only on the random draw. This computes one such component:

```python
import time

from sympy import cos, sin, simplify, symbols, zeros
from sympy.core.random import rng

t, r, th, ph = symbols('t r theta phi')
M, a = symbols('M a', positive=True)
x = (t, r, th, ph)

# Kerr metric in Boyer-Lindquist coordinates
sigma = r**2 + a**2*cos(th)**2
delta = r**2 - 2*M*r + a**2
g = zeros(4, 4)
g[0, 0] = -(1 - 2*M*r/sigma)
g[0, 3] = g[3, 0] = -2*M*a*r*sin(th)**2/sigma
g[1, 1] = sigma/delta
g[2, 2] = sigma
g[3, 3] = (r**2 + a**2 + 2*M*r*a**2*sin(th)**2/sigma)*sin(th)**2
ginv = simplify(g.inv())

# Christoffel symbols of the second kind
Gamma = [[[simplify(sum(ginv[i, l]*(g[l, j].diff(x[k]) + g[l, k].diff(x[j])
                                     - g[j, k].diff(x[l])) for l in range(4))/2)
           for k in range(4)] for j in range(4)] for i in range(4)]

# One Riemann tensor component, R^t_{r t theta}
i, j, k, l = 0, 1, 0, 2
R = (Gamma[i][j][l].diff(x[k]) - Gamma[i][j][k].diff(x[l])
     + sum(Gamma[i][k][m]*Gamma[m][j][l] - Gamma[i][l][m]*Gamma[m][j][k]
           for m in range(4)))

rng.seed(1)  # try 2 for a slow draw
start = time.time()
simplify(R)
print('%.1f seconds' % (time.time() - start))
```

The last `simplify` takes 3.0 s with `rng.seed(1)`. With `rng.seed(2)` it took 100-124 s in other runs, and this script did not finish within 5 minutes. (The Christoffel step is not seeded, so it also varies from run to run.) The polynomial in the reproducer above is the one `trigsimp` passes to `factor` during that `simplify`.

### Cause

`dmp_zz_wang` evaluates all but one variable at random points and factors the univariate image. When the image splits into more factors than the polynomial has (here, any split at all, since `p` is irreducible), Wang's algorithm lifts the image factorization variable by variable with dense multivariate Hensel lifting, which is very expensive, and only discovers at the end that the lift fails. The random tests made before lifting do not reject these points reliably enough.

### Proposed fix: sparse Hensel lifting

The cost comes from the multivariate Hensel lifting step of Wang's EEZ algorithm (Wang 1978), which SymPy implements with dense polynomials. Its worst case is exponential in the number of variables for sparse polynomials. Lifting with sparse interpolation instead was introduced by Zippel and developed by Monagan and Tuncer into MTSHL, a random polynomial time algorithm for sparse factors with a published complexity analysis. Maple has used it for multivariate factorization since 2019. Adapting it would replace the expensive step itself, rather than make unlucky evaluation points less likely:

- R. Zippel, "Newton's iteration and the sparse Hensel algorithm", Proc. SYMSAC '81, ACM, 1981, pp. 68-72.
- M. Monagan and B. Tuncer, "Using sparse interpolation in Hensel lifting", Proc. CASC 2016, Springer LNCS, 2016.
- M. Monagan and B. Tuncer, "The complexity of sparse Hensel lifting and sparse polynomial factorization", J. Symbolic Comput. 99 (2020), 189-230, doi:10.1016/j.jsc.2019.05.001.
- M. Monagan and B. Tuncer, "Polynomial factorization in Maple 2019" (describes the implementation in Maple).
- P. S. Wang, "An improved multivariate polynomial factoring algorithm", Math. Comp. 32 (1978), 1215-1231.

Wang's lifting can stay as a fallback where the sparse method's assumptions fail. An implementation for SymPy is in progress.

### Smaller independent improvement

Before lifting, try more cheap evaluation points (each costs one evaluation and one univariate factorization) and keep the configuration with the fewest univariate factors. This makes an expensive configuration much less likely to be chosen, though it does not change the cost of lifting when one is. An implementation of this in another system that follows SymPy's `factortools.py` factors `p` in 7 ms under any seed, and simplifies all components of the Kerr Riemann tensor in 0.1-0.4 s each, with results identical to SymPy's.

The factors that `factor` returns are canonical, so neither change affects its results.

### Versions

Reproduced with SymPy 1.14.0 and master `6ffeb6a504` (1.15.0.dev3516), Python 3.14.0, macOS arm64, ground types `python`. Since 1.14, `factortools.py` and `core/random.py` have only changed in type annotations and unrelated fixes.

---

*Investigation and write-up assisted by an AI model (Claude); reproduced, timed and reviewed by me.*

Related: #20456 reports the same slowness in `dmp_zz_wang` with a different polynomial.

