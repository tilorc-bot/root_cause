# 24364: Common functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24364](https://github.com/sympy/sympy/issues/24364) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-12-10 |
| **Updated** | 2022-12-11 |

## Body

Is there a plan to add common loss functions like MSE, CrossEntropy to sympy.
Including functions like softmax, sigmoid.

so one could do something like,
```
from sympy import softmax
```
and see the softmax equation, along with adding additional arguments required for softmax
