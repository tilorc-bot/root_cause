# 18459: Matrix assignment with slicing is not consistent with python

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18459](https://github.com/sympy/sympy/issues/18459) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-01-25 |
| **Updated** | 2020-02-11 |

## Body

Hi

Matrix assignment does not take the slicing step into account.
Next code is working as expected
```
from sympy import *
A = zeros(3, 3)
A[1:, 1:] = ones(2, 2)
```
but next one  raises
```
from sympy import *
A = zeros(3, 3)
A[1::2, 1::2] = ones(1, 1)
```

It seems that the `key2bounds` method is ignoring the slicing step.
I guess this should be quite easy to fix... for someone who is already familiar with the sympy development environment.

Thanks
