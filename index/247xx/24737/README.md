# 24737: Tensor Package: TensMul is not checking is_commutative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24737](https://github.com/sympy/sympy/issues/24737) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-17 |
| **Updated** | 2024-09-03 |

## Body

When having non commutative coefficients in a TensMul object, the result may get corrupted by TensMul not checking the is_commutative assumption. Looking through the source code it looks like this could be done in the doit() implementation (line 3409 of tensor.py). My workaround was to derive a class from TensMul and override the doit() method in combination with some decorator magic to avoid TensMul getting called explicitly by some other methods in the module. Still, it's a great package and fun using it :)
