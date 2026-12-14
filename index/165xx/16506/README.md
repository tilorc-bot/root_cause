# 16506: HadamardPower/Product with scalars

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16506](https://github.com/sympy/sympy/issues/16506) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-03-30 |
| **Updated** | 2019-03-31 |

## Body

Should scalar to matrix work?  I think that is a well-defined operation:
```
>>> A = MatrixSymbol('A', 2, 3)
>>> HadamardPower(2, A).as_explicit()

AttributeError: 'Integer' object has no attribute 'shape'
```
Maybe we decide we don't expect that to work..., I'm not sure.

- - - - 

What about a 1x1 matrix to general power?  Should it automatically broadcast the 1x1 to a 2x3?
```
>>> onebyone = Matrix(1,1,[2])
>>> HadamardPower(onebyone, A).as_explicit()
```
(This currently fails b/c of #16505)
