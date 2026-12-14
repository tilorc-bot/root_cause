# 9544: Finite fields

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9544](https://github.com/sympy/sympy/issues/9544) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2015-06-18 |
| **Updated** | 2020-07-06 |

## Body

Hi,
I was looking at the classes representing finite fields and I've noticed two major issues.

First: as far as I know, the FiniteField class can represent only Z/(p) fields, which is counterintuitive - there exist finite fields which aren't of this form.

Second: the constructor in FiniteField class doesn't perform a check if the "mod" argument is a prime number - therefore it's possible to create a "Field" object which is not even a field.

I can work on it. My idea is to create a class representing general (GF(p^n)) fields as a quotient ring Z/(p)[X]/(f), where f is an irreducible polynomial over Z/(p) of degree n.

