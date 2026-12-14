# 12630: Add(*(list of SeqFormulas)) results in an unprintable object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12630](https://github.com/sympy/sympy/issues/12630) |
| **State** | open |
| **Labels** | `core`, `series` |
| **Opened** | 2017-05-11 |
| **Updated** | 2019-03-09 |

## Body

Sympy 1.0-2 from Manjaro repository.

```python
import sympy as sp
x, y = sp.symbols('x, y', commutative=False)
i, k = sp.symbols('i, k', integer=True)
terms = [sp.SeqFormula(y**2*(x*y)**i, (i, 0, k)), sp.SeqFormula(y*(x*y)**i*y, (i, 0, k))]
expr = sp.Add(*terms)
print(expr)
```

Output:

```
Traceback (most recent call last):
  File "test.py", line 6, in <module>
    print(expr)
  File "/usr/lib/python3.6/site-packages/sympy/core/basic.py", line 396, in __str__
    return sstr(self, order=None)
  File "/usr/lib/python3.6/site-packages/sympy/printing/str.py", line 748, in sstr
    s = p.doprint(expr)
  File "/usr/lib/python3.6/site-packages/sympy/printing/printer.py", line 233, in doprint
    return self._str(self._print(expr))
  File "/usr/lib/python3.6/site-packages/sympy/printing/printer.py", line 257, in _print
    return getattr(self, printmethod)(expr, *args, **kwargs)
  File "/usr/lib/python3.6/site-packages/sympy/printing/str.py", line 51, in _print_Add
    terms = self._as_ordered_terms(expr, order=order)
  File "/usr/lib/python3.6/site-packages/sympy/printing/printer.py", line 271, in _as_ordered_terms
    return expr.as_ordered_terms(order=order)
  File "/usr/lib/python3.6/site-packages/sympy/core/expr.py", line 888, in as_ordered_terms
    terms, gens = self.as_terms()
  File "/usr/lib/python3.6/site-packages/sympy/core/expr.py", line 918, in as_terms
    coeff, _term = term.as_coeff_Mul()
AttributeError: 'SeqFormula' object has no attribute 'as_coeff_Mul'
```
