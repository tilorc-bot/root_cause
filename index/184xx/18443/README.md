# 18443: Running holonomic test by itself generates errors, as part of full test suite no.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18443](https://github.com/sympy/sympy/issues/18443) |
| **State** | open |
| **Labels** | `Testing`, `holonomic` |
| **Opened** | 2020-01-23 |
| **Updated** | 2020-01-25 |

## Body

When I run the full test suite on master everything is fine, however if I run holonomic test by itself it errors out:
```
~/vmshared/python/sympy {master}$ bin/test holonomic/tests/test_holonomic
================================================= test process starts =================================================
executable:         C:\Program Files (x86)\Python36-32\python.exe  (3.6.5-final-0) [CPython]
architecture:       32-bit
cache:              yes
ground types:       python
numpy:              1.17.1
random seed:        96404812
hash randomization: on (PYTHONHASHSEED=501392039)

sympy\holonomic\tests\test_holonomic.py[27] .............E.....E.......                                          [FAIL]

_______________________________________________________________________________________________________________________
___________________________ sympy\holonomic\tests\test_holonomic.py:test_expr_to_holonomic ____________________________
Traceback (most recent call last):
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\tests\test_holonomic.py", line 489, in test_expr_to_holonomic
    p = expr_to_holonomic(besselj(2, x))
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 2392, in expr_to_holonomic
    sol = _convert_meijerint(func, x, initcond=False, domain=domain)
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 2822, in _convert_meijerint
    sol = fac_list[0] * coeff * from_meijerg(m, initcond=initcond, domain=domain)
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 2254, in from_meijerg
    r2 *= x * Dx - b[i]
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 290, in __sub__
    return self + (-1) * other
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 278, in __add__
    list_other = [((self.parent).base).from_sympy(sympify(other))]
  File "c:\users\tom\vmshared\python\sympy\sympy\polys\domains\old_polynomialring.py", line 251, in from_sympy
    rep[k] = self.dom.from_sympy(v)
  File "c:\users\tom\vmshared\python\sympy\sympy\polys\domains\pythonrationalfield.py", line 40, in from_sympy
    raise CoercionFailed("expected `Rational` object, got %s" % a)
sympy.polys.polyerrors.CoercionFailed: expected `Rational` object, got nan
_______________________________________________________________________________________________________________________
_______________________________ sympy\holonomic\tests\test_holonomic.py:test_to_meijerg _______________________________
Traceback (most recent call last):
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\tests\test_holonomic.py", line 718, in test_to_meijerg
    assert hyperexpand(expr_to_holonomic(besselj(2, x), lenics=3).to_meijerg()) == besselj(2, x)
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 2392, in expr_to_holonomic
    sol = _convert_meijerint(func, x, initcond=False, domain=domain)
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 2822, in _convert_meijerint
    sol = fac_list[0] * coeff * from_meijerg(m, initcond=initcond, domain=domain)
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 2254, in from_meijerg
    r2 *= x * Dx - b[i]
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 290, in __sub__
    return self + (-1) * other
  File "c:\users\tom\vmshared\python\sympy\sympy\holonomic\holonomic.py", line 278, in __add__
    list_other = [((self.parent).base).from_sympy(sympify(other))]
  File "c:\users\tom\vmshared\python\sympy\sympy\polys\domains\old_polynomialring.py", line 251, in from_sympy
    rep[k] = self.dom.from_sympy(v)
  File "c:\users\tom\vmshared\python\sympy\sympy\polys\domains\pythonrationalfield.py", line 40, in from_sympy
    raise CoercionFailed("expected `Rational` object, got %s" % a)
sympy.polys.polyerrors.CoercionFailed: expected `Rational` object, got nan
```
I have seen this before with the vector module, some kind of global state dependancy which is set by a previous test?

