# 20053: Can sympy.prime be symbolically evaluated?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20053](https://github.com/sympy/sympy/issues/20053) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2020-09-05 |
| **Updated** | 2020-09-08 |

## Body

Hey all. I'm a contributor for [mathics/Mathics](https://github.com/mathics/Mathics) and I'm trying to fix the following test case:
```
Test failed: Product in Reference of built-in symbols / Arithmetic functions
Product[Prime[k], {k, 1, 12}]

Result: Prime[k] ^ 12
Wanted: 7420738134810

Additional output:
Prime::intpp: Positive integer argument expected in Prime[k].
Prime::intpp: Positive integer argument expected in Prime[k].
```

Fixing this test case would translate to doing something like the following in SymPy:

```
>>> from sympy import prime
>>> from sympy.abc import n
>>> prime(n)
Traceback (most recent call last):
  File "/home/pablo/.local/lib/python3.6/site-packages/sympy/core/compatibility.py", line 373, in as_int
    return operator.index(n)
TypeError: 'Symbol' object cannot be interpreted as an integer

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/pablo/.local/lib/python3.6/site-packages/sympy/ntheory/generate.py", line 383, in prime
    n = as_int(nth)
```

The reason I'm trying to do such a weird thing is because I want to use it in the following matter:

```
>>> from sympy import product
>>> product(prime(n), (n, 1, 7))
```

I understand there are things like `primerange` that could produce similar results, but I'm not interested in those things. I need a more general solution that allows me to resolve `prime(n)` to the nth prime number if `n` is a non-negative integer and to `prime(n)` otherwise.
