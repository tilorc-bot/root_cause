# 16484: Implement HadamardPower/Product doit()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16484](https://github.com/sympy/sympy/issues/16484) |
| **State** | open |
| **Labels** | `Needs Decision`, `matrices`, `matrices.expressions` |
| **Opened** | 2019-03-29 |
| **Updated** | 2019-10-26 |

## Body

`hadamard_product` is supposed to evaluate but it does not (#8557) and it doesn't seem to be bothering anyone.  So let's:
1. deprecate `hadamard_product`.
2. implement doit for HadamardProduct.
3. have HadamardProduct evaluate when it can.
4. have `HadamardProduct(..., evaluate=False)` DTRT

Or if this is controversial, I suppose we can do 2. thru 4. and not 1. for SymPy 1.5

cc @Upabjojr
