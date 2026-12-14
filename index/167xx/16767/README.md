# 16767: Subscript unicode printing behavior inconsistency between 2.7 & 3

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16767](https://github.com/sympy/sympy/issues/16767) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2019-05-02 |
| **Updated** | 2020-06-24 |

## Body

In Python 2.7:

```python
>>> from sympy import *
>>> init_printing(use_unicode=True)
>>> symbols('e_t e_x e_y e_z e_r e_theta, e_phi')
(e_t, eₓ, e_y, e_z, eᵣ, e_θ, eᵩ)
```

In Python 3.7:

```python
>>> from sympy import *
>>> init_printing(use_unicode=True)
>>> symbols('e_t e_x e_y e_z e_r e_theta, e_phi')
(eₜ, eₓ, e_y, e_z, eᵣ, eₜₕₑₜₐ, eᵩ)
```

Particularly, please note `t` and `theta`.
