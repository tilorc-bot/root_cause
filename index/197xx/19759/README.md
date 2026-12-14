# 19759: Group, Ring and Field in SymPy?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19759](https://github.com/sympy/sympy/issues/19759) |
| **State** | open |
| **Labels** | `algebras` |
| **Opened** | 2020-07-13 |
| **Updated** | 2020-07-23 |

## Body

While trying to implement function field to #19750, I found out that it would be good to include the vector space on which the mappings are defined into `args`. There are `Domain`, `Field`, `Ring`, etc in `Poly` module, but they are not subclass of `Basic` thus cannot be included in `args`.

Has there been any attempt to implement it as strict SymPy object? I think it would be good to have these in `algebras` module.
