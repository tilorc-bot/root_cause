# 6857: Sphinx SymPy Live code blocks

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6857](https://github.com/sympy/sympy/issues/6857) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `SymPy Live`, `imported`, `polys` |
| **Opened** | 2013-04-15 |
| **Updated** | 2021-11-19 |

## Body

```
http://docs.sympy.org/0.7.2/modules/polys/reference.html#sympy.polys.polytools.nth_power_roots_poly Something looks very off about those examples: it is really just one block of code, but it is rendered as five different ones, each with its own link to run in SymPy Live. Worse, each block depends on the previous one. So if you click on one of the later ones without first clicking on the earlier ones, you get an error.

I assume there are many such examples throughout the docs.
```

Original issue for #6857: http://code.google.com/p/sympy/issues/detail?id=3758
Original author: https://code.google.com/u/111461499536629158271/

