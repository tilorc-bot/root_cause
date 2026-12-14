# 29095: Early coprime detection for sparse multivariate polynomial GCD

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29095](https://github.com/sympy/sympy/issues/29095) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2026-02-03 |
| **Updated** | 2026-02-28 |

## Body

### Problem

For sparse multivariate polynomials, GCD pipeline performs deflation and
enters heuristic/PRS GCD even when the polynomials are coprime, leading to
unnecessary overhead for high-degree sparse inputs.

Tested with:
- SymPy: 1.15.0.dev
- Python: 3.12.3

### Examples

#### Example 1: low degree sparse (coprime)
```python
from sympy import symbols, Poly
from time import perf_counter

x, y = symbols('x y')

f = Poly(x**3 + y**3 + 1, x, y)
g = Poly(x**2 + y**2 + 1, x, y)

t0 = perf_counter()
h = f.gcd(g)
t1 = perf_counter()

print("Time:", t1 - t0)
print("GCD:", h)
```
Output:
```
Time: 0.00022981899928709026
GCD: Poly(1, x, y, domain='ZZ')
```
#### Example 2: higher degree sparse (coprime)
```python
f = Poly(x**500 + y**500 + 1, x, y)
g = Poly(x**499 + y**499 + 1, x, y)

t0 = perf_counter()
h = f.gcd(g)
t1 = perf_counter()

print("Time:", t1 - t0)
print("GCD:", h)
```
Output:
```
Time: 1.2828751569995802
GCD: Poly(1, x, y, domain='ZZ')
```
#### Example 3: very high degree sparse (coprime)
```python
f = Poly(x**1000 + y**1000 + 1, x, y)
g = Poly(x**999 + y**999 + 1, x, y)

t0 = perf_counter()
h = f.gcd(g)
t1 = perf_counter()

print("Time:", t1 - t0)
print("GCD:", h)
```
Output:
```
Time: 16.27896119700017
GCD: Poly(1, x, y, domain='ZZ')
```
### Analysis

The current call chain is:

`Poly.gcd → dmp_gcd → dmp_inner_gcd → dmp_multi_deflate → _dmp_inner_gcd`.

There does not appear to be an early coprime test after deflation and before
entering `_dmp_inner_gcd`, so sparse coprime inputs still trigger heuristic and
PRS GCD.

Basic tests like variable exclusion test is already there.


I checked it for both ZZ and QQ domain.

```python
J, (f, g) = dmp_multi_deflate((f, g), u, K)
h, cff, cfg = _dmp_inner_gcd(f, g, u, K)
```
### Possible direction

A conservative coprime test could be added after `dmp_multi_deflate` and before
`_dmp_inner_gcd`, using only sufficient conditions (e.g. monomial support,
content, variable exclusion), so correctness is preserved while avoiding
unnecessary work.

