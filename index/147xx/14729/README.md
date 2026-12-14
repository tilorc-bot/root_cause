# 14729: Autowrap compilation fails with power in helper function input.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14729](https://github.com/sympy/sympy/issues/14729) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2018-05-21 |
| **Updated** | 2018-05-30 |

## Body

#### Setup:
```
>>> import sympy
>>> import sympy.utilities.autowrap
>>> from sympy.abc import *
>>> fu = sympy.Function('fu')
```
#### Behaviour with other operations in function input:
```
>>> sympy.utilities.autowrap.autowrap(fu(a+b), helpers=['fu', s, [s]], backend='cython')(a=2, b=3)
5.0
>>> sympy.utilities.autowrap.autowrap(fu(a/b), helpers=['fu', s*2, [s]], backend='cython')(a=2, b=3)
1.3333333333333333
```
#### GCC error with `sympy.power.Pow()` in function input:
```
>>> sympy.utilities.autowrap.autowrap(fu(a**b), helpers=['fu', s, [s]], backend='cython')(a=2, b=3)
(...)
wrapped_code_18.c: In function ‘autofunc’:
wrapped_code_18.c:10:27: error: invalid type argument of unary ‘*’ (have ‘double’)
    autofunc_result = fu(a**b);
                           ^~
error: command 'gcc' failed with exit status 1
>>> sympy.utilities.autowrap.autowrap(fu(1+a**b), helpers=['fu', s, [s]], backend='cython')(a=2, b=3)
(...)
wrapped_code_4.c: In function ‘autofunc’:
wrapped_code_4.c:10:27: error: invalid type argument of unary ‘*’ (have ‘double’)
    autofunc_result = fu(a**b + 1);
                           ^~
error: command 'gcc' failed with exit status 1
```

