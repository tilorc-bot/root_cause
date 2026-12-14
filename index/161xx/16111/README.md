# 16111: Matrix sympify in SymEngine

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16111](https://github.com/sympy/sympy/issues/16111) |
| **State** | open |
| **Labels** | `SymEngine`, `core.sympify`, `matrices` |
| **Opened** | 2019-03-01 |
| **Updated** | 2019-03-01 |

## Body

<img src="https://user-images.githubusercontent.com/34944973/53619162-b8065e80-3c31-11e9-92c2-78b268747232.png" width="512px">

Also may relate to the issue #15790.
But symengine python wrapper preserves mutability 

https://github.com/symengine/symengine.py/blob/5179f1718683ec29954b5a21a457acea66363c19/symengine/lib/symengine_wrapper.pyx#L446-L455
