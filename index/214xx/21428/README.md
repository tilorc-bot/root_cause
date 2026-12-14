# 21428: 'FractionField' object has no attribute 'order'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21428](https://github.com/sympy/sympy/issues/21428) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-05-04 |
| **Updated** | 2021-05-04 |

## Body

Should `old_frac_field` have the same `order` attribute as `old_poly_ring`?
```python
In [8]: QQ.poly_ring(x).order
Out[8]: LexOrder()

In [9]: QQ.frac_field(x).order
Out[9]: LexOrder()

In [10]: QQ.old_poly_ring(x).order
Out[10]: ReversedGradedLexOrder()

In [11]: QQ.old_frac_field(x).order
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-11-540b14dd168f> in <module>
----> 1 QQ.old_frac_field(x).order
```
This comes up in e.g.:
```python
In [12]: ZZ.unify(QQ.old_frac_field(x))
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-12-e21598650868> in <module>
----> 1 ZZ.unify(QQ.old_frac_field(x))

~/current/sympy/sympy/sympy/polys/domains/domain.py in unify(K0, K1, symbols)
    725             domain = K0_ground.unify(K1_ground)
    726             symbols = _unify_gens(K0_symbols, K1_symbols)
--> 727             order = K0.order if K0.is_Composite else K1.order
    728 
    729             if ((K0.is_FractionField and K1.is_PolynomialRing or

AttributeError: 'FractionField' object has no attribute 'order'
```
