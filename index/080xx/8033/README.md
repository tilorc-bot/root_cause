# 8033: Error in pretty print of polynomial according to product order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8033](https://github.com/sympy/sympy/issues/8033) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2014-09-13 |
| **Updated** | 2019-04-26 |

## Body

(sympy 0.7.5, Python 2.7)

Constructed an elimination order by using product order, and was able to use it successfully everywhere, until it came time to print.

Steps to replicate:

```python
import sympy
t, x, y, z = sympy.symbols('t x y z')

f = t**2+x**2+y**2+z**2
g = t**2+2*x**2-x_y-z__2
h = t+y__3-z_*3

e_order = sympy.polys.orderings.build_product_order((("lex",t),("grevlex", x, y, z)), [t, x, y, z])
b = sympy.groebner([f,g,h], t, x, y, z, order=e_order)
sympy.pprint(b)
```
triggers an IndexError in orderings.py, line 249.

On the other hand, replacing the final print statement with: "sympy.pprint(b[:])" (so that it doesn't try to print the polynomial in order), makes it "work", and the groebner basis is computed correctly.

