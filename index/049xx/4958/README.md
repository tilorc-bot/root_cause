# 4958: Enhanced "subs" method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4958](https://github.com/sympy/sympy/issues/4958) |
| **State** | open |
| **Labels** | `Bug`, `Needs Review`, `core`, `imported` |
| **Opened** | 2010-03-12 |
| **Updated** | 2019-04-24 |

## Body

```
In a lot of cases it is useful to have the possibility to make
substitutions of the type:

> expr.subs(pattern, repl)

where "pattern" is an expression, containing some wild symbols, that is
matched against "expr" and its subparts.
For example, to "simplify" a polynomial in a ring R in which x**3 = x, you
could write something like:

> p = Wild('p')
> q = Wild('q', properties=(lambda w: w.is_Integer and w > 2,))
> sr = (p**q, p**(q - 2*floor((q - 1)/2)))
> expr = 6*x**2 *y**2  + 4*x*y**3  + 4*y*x**3  + x**4  + y**4
> expr.subs(*sr)
8*x*y + x**2 + y**2 + 6*x**2*y**2

To achieve that result, I added a flag "wild" to the Basic method "subs"
(its default value is False).
If "wild" is false or "pattern" doesn't contain wild symbols, subs behaves
as usually. 
When "wild" is true and "pattern" does contain wild symbols, instead,
"subs" behaves as described above.
The attached patch implements those changes. I'd be happy if it was of some
utility for the Sympy project.
```

Original issue for #4958: http://code.google.com/p/sympy/issues/detail?id=1859
Original author: https://code.google.com/u/113439537951550657498/

