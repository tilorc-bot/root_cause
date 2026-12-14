# 12880: Matrices with ring entries

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12880](https://github.com/sympy/sympy/issues/12880) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2017-07-03 |
| **Updated** | 2019-03-06 |

## Body

The standard matrix classes currently create only matrices with entries of expression types. Integer matrices have entries of type `Integer` and the entries of rational matrices have type `Rational`. Instances of the standard matrix classes with entries in the more efficient `ZZ` and `QQ` domains cannot be created.

It should be possible to create matrices with entries in any ring by changing the `_sympify` attribute to `ring` in matrices. All SymPy domains are callable and create objects belonging to the domain. For example, `ZZ(0)` is `ZZ.zero` instead of `S.Zero`. In particular, calling the `EX` domain will create expressions by running `sympify`.

The ring could be given as a keyword attribute, or possibly derived from the input entries if they are of a domain type. The current behaviour could be preserved by using `EX` as the default ring.

Changing `_sympify` to `ring` would probably suffice in most parts of the matrix module but `MatrixSpecial` should be modified to use `ring(0)` and `ring(1)` instead of `S.Zero` and `S.One`.

cc @siefkenj 
