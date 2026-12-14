# 17731: Sympy caching isn't unique/ clear_cache misses part of the cache

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17731](https://github.com/sympy/sympy/issues/17731) |
| **State** | open |
| **Labels** | `core.cache`, `polys` |
| **Opened** | 2019-10-14 |
| **Updated** | 2019-10-15 |

## Body

So we came across this issue as our software (Devito) relies a lot on Sympy symbolic features.

Devito is based on devito symbolic manipulation and attached data (numpy array) to sympy's symbols. We rely on Sympy's cache to free our objects that can be very heavy memory-wise (up to O(1e2) Gb per symbol). There are however a few cases where clearing the Sympy cached does not release the memory because subparts of Sympy retain references to these objects in their own "sub-cache" that are to cleared at Sympy's `clear_cache`.

Some of the caches we found are:
```
sympy.polys.rings._ring_cache
sympy.polys.fields._field_cache
sympy.polys.domains.modularinteger._modular_integer_cache
sympy.polys.rootoftools.ComplexRootOf....
```

And there may be other ones as these ones have been found following the `sympy.solve` trace that was/is causing us memory leaks.

