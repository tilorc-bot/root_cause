# 13886: Raise an exception for non-prime p in FiniteFIeld(p)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13886](https://github.com/sympy/sympy/issues/13886) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2018-01-10 |
| **Updated** | 2020-06-19 |

## Body

This is meant to be someone's first issue to fix. As noted in #9544, the FiniteField class does not check that the input  makes sense. 
```
>>> FiniteField(42)
GF(42)    # there is no such thing
>>> FiniteField(9).characteristic()
9   # GF(9) exists but it is of characteristic 3; not this object. 
```
Only prime orders are currently by this class, so its `__init__` method [here](https://github.com/sympy/sympy/blob/9670ff89dd8bff7878c6d636ec4f493b87d092df/sympy/polys/domains/finitefield.py#L28) should check the primality of the argument and raise `ValueError("Only fields of prime order are supported")` if it isn't. SymPy has [isprime](http://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.primetest.isprime) for primality testing. 

A test should be added as well: `raises(ValueError, lambda: FiniteField(42))`. Somewhere [here](https://github.com/sympy/sympy/tree/9670ff89dd8bff7878c6d636ec4f493b87d092df/sympy/polys/domains/tests), perhaps in a new file? There is no `test_finitefield.py` yet. 
