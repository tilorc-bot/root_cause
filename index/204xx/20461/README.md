# 20461: Eq(Product(4*n**2/(4*n**2 - 1), (n, 1, oo)), pi/2) incorrectly gives False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20461](https://github.com/sympy/sympy/issues/20461) |
| **State** | open |
| **Labels** | `Performance`, `Wrong Result`, `concrete`, `core.evalf` |
| **Opened** | 2020-11-20 |
| **Updated** | 2020-11-30 |

## Body

`Eq(Product(4*n**2/(4*n**2 - 1), (n, 1, oo)), pi/2)` takes about a minute and a half to create, then returns False. This is wrong, as this is the Wallis product formula https://en.wikipedia.org/wiki/Wallis_product. It seems to be spending a lot of time trying to evalf the product. So there are two issues here

- Eq shouldn't be doing evalf just to create the object, as it is potentially expensive.
- The logic is incorrect. 
