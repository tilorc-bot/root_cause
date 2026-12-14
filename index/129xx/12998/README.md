# 12998: degree(f, var) is much slower than Poly(f).degree(var), (27x with this particular poly)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12998](https://github.com/sympy/sympy/issues/12998) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-07-19 |
| **Updated** | 2019-05-10 |

## Body

Environment: Python 3.6.2 Windows 7 64 bit, sympy-1.1.2.dev0
I have `c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, e = symbols("c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, e")`
and f is a big polynomial in those variables (about 3 KB. I can supply it if necessary.)

With this particular polynomial, it's 27x slower. It depends on how many other variables you have, because the speed difference exactly mirrors the speed difference between `Poly(f)` and `Poly(f, var)`. The slowness of the latter, I believe, comes from the fact that it collects (groups) other expressions with respect to the gen; e.g., `(c6**2*c7+c9)*c5**3` rather than `c6**2*c7*c5**3 + c9*c5**3`
This particular poly is slow in that case I think because of the variable 'e'. The entire expression is divided by `(e + 1)**2`
```
>>> import timeit
>>> timeit.timeit("degree(f, c5)", globals=globals(),number=20)
77.93264110297285
>>> timeit.timeit("Poly(f).degree(c5)", globals=globals(),number=20)
2.8491278389856802
>>> timeit.timeit("Poly(f, c5).degree(c5)", globals=globals(),number=20)
76.83273219671321
>>> timeit.timeit("Poly(f, c5).degree()", globals=globals(),number=20)
76.76366221456271
>>> timeit.timeit("degree(Poly(f), c5)", globals=globals(),number=20)
82.97735007488563

>>> timeit.timeit("Poly(f)", globals=globals(),number=20)
2.8515836769865928
>>> timeit.timeit("Poly(f,c5)", globals=globals(),number=20)
76.90350300568389
>>> 
```
Substituting 1 into e brought the magnitude to being 2.4x slower. So it clearly depends on the nature of the polynomial.
```
>>> f_s = f.subs(e, 1)
>>> timeit.timeit("Poly(f_s).degree(c5)", globals=globals(),number=20)
0.7284983894460311
>>> timeit.timeit("degree(f_s,c5)", globals=globals(),number=20)
1.7457319299974188
```
The same issues apply to `degree_list` only when gens are given. With no gens, since it calls `Poly(f, *gens, **args)`, it will call `Poly(f)` which does no collecting.
It's fairly difficult to get around this for degree_list while still retaining its original behavior when gens are given to it. Perhaps the Poly constructor could have an option to not collect with respect to the gens?
