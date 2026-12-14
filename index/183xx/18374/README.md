# 18374: reproducible test failure in master: iroot() requires 'mpz','int' arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18374](https://github.com/sympy/sympy/issues/18374) |
| **State** | open |
| **Labels** | `core`, `external` |
| **Opened** | 2020-01-18 |
| **Updated** | 2022-03-28 |

## Body

I now have a 100% reproducible local test failure with master:
```
python3 bin/test test_evalf
=========================================================== test process starts ===========================================================executable:         /usr/bin/python3  (3.6.8-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       gmpy 2.0.8
numpy:              None
random seed:        24739579
hash randomization: on (PYTHONHASHSEED=809980769)

sympy/core/tests/test_evalf.py[54] ...E..f.f.............................................                                            [FAIL]
____________________________________________________________________________________________________________________________________________
____________________________________________ sympy/core/tests/test_evalf.py:test_evalf_powers _____________________________________________Traceback (most recent call last):
  File "/root/sympy/sympy/core/cache.py", line 96, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/root/sympy/sympy/core/power.py", line 313, in __new__
    obj = b._eval_power(e)
  File "/root/sympy/sympy/core/numbers.py", line 2350, in _eval_power
    x, xexact = integer_nthroot(abs(self.p), expt.q)
  File "/root/sympy/sympy/core/power.py", line 75, in integer_nthroot
    x, t = gmpy.iroot(y, n)
TypeError: iroot() requires 'mpz','int' arguments

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/root/sympy/sympy/core/tests/test_evalf.py", line 47, in test_evalf_powers
    assert NS('2**(1/10**50)', 15) == '1.00000000000000'
  File "/root/sympy/sympy/core/tests/test_evalf.py", line 17, in NS
    return sstr(sympify(e).evalf(n, **options), full_prec=True)
  File "/root/sympy/sympy/core/sympify.py", line 381, in sympify
    expr = parse_expr(a, local_dict=locals, transformations=transformations, evaluate=evaluate)
  File "/root/sympy/sympy/parsing/sympy_parser.py", line 1008, in parse_expr
    return eval_expr(code, local_dict, global_dict)
  File "/root/sympy/sympy/parsing/sympy_parser.py", line 903, in eval_expr
    code, global_dict, local_dict)  # take local objects in preference
  File "<string>", line 1, in <module>
  File "/root/sympy/sympy/core/expr.py", line 212, in __pow__
    return self._pow(other)
  File "/root/sympy/sympy/core/decorators.py", line 253, in _func
    return func(self, other)
  File "/root/sympy/sympy/core/decorators.py", line 129, in binary_op_wrapper
    return func(self, other)
  File "/root/sympy/sympy/core/expr.py", line 208, in _pow
    return Pow(self, other)
  File "/root/sympy/sympy/core/cache.py", line 98, in wrapper
    retval = func(*args, **kwargs)
  File "/root/sympy/sympy/core/power.py", line 313, in __new__
    obj = b._eval_power(e)
  File "/root/sympy/sympy/core/numbers.py", line 2350, in _eval_power
    x, xexact = integer_nthroot(abs(self.p), expt.q)
  File "/root/sympy/sympy/core/power.py", line 75, in integer_nthroot
    x, t = gmpy.iroot(y, n)
TypeError: iroot() requires 'mpz','int' arguments
```

I suppose this has been introduced by #18276.
Ping @Smit-create @asmeurer 

