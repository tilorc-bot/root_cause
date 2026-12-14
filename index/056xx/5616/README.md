# 5616: Decorator for requiring modules in tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5616](https://github.com/sympy/sympy/issues/5616) |
| **State** | open |
| **Labels** | `Enhancement`, `Testing`, `imported` |
| **Opened** | 2011-06-24 |
| **Updated** | 2021-11-19 |

## Body

```
From https://github.com/asmeurer/sympy/commit/b1e10b0e0b85a5a8d92441040819ad05eb20ed05#commitcomment-445587 It might be convenient to have a decorator like

@require(np, message="numpy not installed or Python too old.")
@require(scipy, message="scipy not installed.")
def test_scalar_scipy_sparse():
[…]

That handled the logic of skipping a test if the given libraries are not installed.  

Also, should skip() be a decorator?
```

Original issue for #5616: http://code.google.com/p/sympy/issues/detail?id=2517
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

