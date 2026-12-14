# 28947: [examples] An example of computing Riemann tensor using tensor module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28947](https://github.com/sympy/sympy/issues/28947) |
| **State** | open |
| **Labels** | `Documentation`, `tensor` |
| **Opened** | 2026-01-15 |
| **Updated** | 2026-09-01 |

## Body

I noticed that there isn't much tutorial and examples for using the tensor module. But the functionalities of sympy.tensor are well-suited for symbolic computations of Riemann and Ricci tensors in general relativity, for physicists in the high energy physics community that prefer Python over Mathematica. Would it be beneficial to add some examples and tutorials of computations of Ricci tensors, for e.g. the Schwarzschild metric? One would be able to check that the solution satisfies the Einstein equation, which is quite laborious by hand.

An example notebook that does such thing is in https://github.com/dcheng728/brane_solns/blob/main/schwarzschild_sympy_tensor.ipynb. 
