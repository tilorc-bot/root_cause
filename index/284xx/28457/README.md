# 28457: Tensorfication for lambdify(method="torch") — wrap scalars in torch.tensor

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28457](https://github.com/sympy/sympy/issues/28457) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-10-07 |
| **Updated** | 2025-11-04 |

## Body

When using sympy.lambdify with method="torch", scalar constants are not automatically converted to torch.tensor objects. This leads to errors for functions that strictly expect tensor inputs, such as torch.min, torch.max, and similar operations.

Example:
```
import sympy as sp
x = sp.Symbol("x")
f = sp.lambdify(x, sp.Max(1.0, x), "torch")
f(torch.tensor(0.5))  # previously failed
```
An error occurs because 1.0 is a Python float rather than a torch.Tensor.

_Expected behavior_
Scalars should be automatically wrapped with torch.tensor() during lambdification so that mixed expressions like sp.Max(1.0, x) work seamlessly with PyTorch tensors.

_Proposed fix (implemented in MR)_
Automatically wrap scalar constants in torch.tensor() when generating the lambda function with method="torch". This ensures more robust behavior and compatibility with PyTorch operations.
