# 19476: different general indices should be substitued by different Fermi indices consistently in wicks function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19476](https://github.com/sympy/sympy/issues/19476) |
| **State** | open |
| **Labels** | `physics` |
| **Opened** | 2020-06-02 |
| **Updated** | 2020-06-03 |

## Body

The wicks function in the second quantization module should substitute general indices labeled with different symbols with Fermi indices with different symbols as well.

Consider the following situation:

```python
from sympy import *
from sympy.physics.secondquant import *
p,q,r,s = symbols('p q r s',cls=Dummy)
i,j,k,l = symbols('i j k l',below_fermi=True,cls=Dummy)
a,b,c,d = symbols('a b c d',above_fermi=True,cls=Dummy)
h = Function('h')
v = Function('v')
H0 = h(p,q)*Fd(p)*F(q) + S.Half*v(p,q,r,s)*Fd(p)*Fd(q)*F(s)*F(r)
wicks(H0,keep_only_fully_contracted=True)
```
this returns
```python
h(_p, _q)*KroneckerDelta(_i, _q)*KroneckerDelta(_p, _q) - v(_p, _q, _r, _s)*KroneckerDelta(_i, _s)*KroneckerDelta(_i, _r)*KroneckerDelta(_p, _s)*KroneckerDelta(_q, _r)/2 + v(_p, _q, _r, _s)*KroneckerDelta(_i, _r)*KroneckerDelta(_i, _s)*KroneckerDelta(_p, _r)*KroneckerDelta(_q, _s)/2
```
However, because `s` and `r` are different indices, the `KroneckerDelta` coming out from wicks should take this into account and for instance, the term
```python
v(_p, _q, _r, _s)*KroneckerDelta(_i, _s)*KroneckerDelta(_i, _r)*KroneckerDelta(_p, _s)*KroneckerDelta(_q, _r)/2
```
should be something like
```python
v(_p, _q, _r, _s)*KroneckerDelta(_i, _s)*KroneckerDelta(_j, _r)*KroneckerDelta(_p, _s)*KroneckerDelta(_q, _r)/2
```
that is, the Kronecker deltas making sure that both `s` and `r` act below the Fermi level should be with different indices `i` and `j` and not both of them with the index `i`.
