# 20608: Multivariate polynomial quotient rings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20608](https://github.com/sympy/sympy/issues/20608) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-12-15 |
| **Updated** | 2023-02-09 |

## Body

I want to construct a domain in two symbols c and s that behave as `sin(t)` and `cos(t)` with the requirement that `s**2 + c**2 = 1` so that powers of either `c` or `s` can be transformed into the other. Using `old_poly_ring` and a quotient ring seems to work:
```python
In [1]: s, c = symbols('s, c')

In [2]: K = QQ.old_poly_ring(s, c) / [s**2 + c**2 - 1]

In [3]: p = K.to_sympy

In [4]: c = K.convert(c)

In [5]: s = K.convert(s)

In [6]: p(c**2)
Out[6]: 
 2
c 

In [7]: p(s**2)
Out[7]: 
     2
1 - c 

In [8]: p(s**2 + c**2)
Out[8]: 1

In [9]: p(s**3)
Out[9]: 
   2      
- c ⋅s + s

In [10]: p(s**3 + s*c**2)
Out[10]: s
```
So far so good but now I get:
```python
In [11]: p(s**4)
Out[11]: 
 4    2    2
c  - c  + s 

In [12]: p(s**4 * c**2*s**2)
Out[12]: 
   8      6    4  2    4    2  2
- c  + 2⋅c  - c ⋅s  - c  + c ⋅s 
```
Here it seems that powers of s are not being fully reduced. The last example could be `s**2` or `1 - c**2`.

Is that just a bug in QuotientRing?

Is there a way to construct a domain like this in sympy?
