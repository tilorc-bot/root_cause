# 9983: Product(1 + 1/n**(S(2)/3), (n, 1, oo)).doit() raise RunTimeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9983](https://github.com/sympy/sympy/issues/9983) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2015-10-11 |
| **Updated** | 2016-01-11 |

## Body

```
gxyd@swap:~/Public/sympy$ python3.4
Python 3.4.3 (default, Jul 28 2015, 18:20:59) 
[GCC 4.8.4] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> n = Symbol('n', integer=True, positive=True)
>>> Product(1 + 1/n**(S(2)/3), (n, 1, oo)).doit()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 220, in doit
    g = self._eval_product(f, (i, a, b))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
  File "/home/gxyd/Public/sympy/sympy/concrete/products.py", line 283, in _eval_product
    p = self._eval_product(p, (k, a, n))
RuntimeError: maximum recursion depth exceeded while calling a Python object
```

Though as far as the expected answer is concerned. Since the product `diverges` hence `oo` is the expected answer.

