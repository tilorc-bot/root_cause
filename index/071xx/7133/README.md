# 7133: concrete/products.py: _eval_product() infinite recursion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7133](https://github.com/sympy/sympy/issues/7133) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2013-09-29 |
| **Updated** | 2019-04-16 |

## Body

```
x=symbols('x')
n,k = symbols('n k', integer=True, positive=True)
Product(x**2-2*x*cos(k*pi/n)+1, (k,1,n-1)).doit()
```
Produces infinite recursion:
```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/pape/sympy/sympy/concrete/products.py", line 303, in doit
    g = self._eval_product(f, (i, a, b))
  File "/home/pape/sympy/sympy/concrete/products.py", line 362, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/pape/sympy/sympy/concrete/products.py", line 362, in _eval_product
...

...
    p = self._eval_product(p, (k, a, n))
  File "/home/pape/sympy/sympy/concrete/products.py", line 342, in _eval_product
    elif term.is_polynomial(k):
  File "/home/pape/sympy/sympy/core/expr.py", line 2211, in is_polynomial
    return self._eval_is_polynomial(syms)
  File "/home/pape/sympy/sympy/core/add.py", line 439, in _eval_is_polynomial
    return all(term._eval_is_polynomial(syms) for term in self.args)
  File "/home/pape/sympy/sympy/core/add.py", line 439, in <genexpr>
    return all(term._eval_is_polynomial(syms) for term in self.args)
  File "/home/pape/sympy/sympy/core/mul.py", line 913, in _eval_is_polynomial
    return all(term._eval_is_polynomial(syms) for term in self.args)
  File "/home/pape/sympy/sympy/core/mul.py", line 913, in <genexpr>
    return all(term._eval_is_polynomial(syms) for term in self.args)
  File "/home/pape/sympy/sympy/core/expr.py", line 2141, in _eval_is_polynomial
    if self.free_symbols.intersection(syms) == set([]):
  File "/home/pape/sympy/sympy/core/basic.py", line 559, in free_symbols
    return reduce(union, [arg.free_symbols for arg in self.args], set())
  File "/home/pape/sympy/sympy/core/basic.py", line 559, in free_symbols
    return reduce(union, [arg.free_symbols for arg in self.args], set())
  File "/home/pape/sympy/sympy/core/basic.py", line 559, in free_symbols
    return reduce(union, [arg.free_symbols for arg in self.args], set())
  File "/home/pape/sympy/sympy/core/symbol.py", line 136, in free_symbols
    return set([self])
RuntimeError: maximum recursion depth exceeded
```

Original issue for #7133: http://code.google.com/p/sympy/issues/detail?id=4034
Original author: https://code.google.com/u/118279007905392951376/

