# 16999: fresnelc/fresnels.as_real_imag with extended_real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16999](https://github.com/sympy/sympy/issues/16999) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-06-08 |
| **Updated** | 2019-06-10 |

## Body

```
from sympy import Symbol, fresnelc, fresnels
x = Symbol('x', extended_real=True)
fresnelc(x).as_real_imag()
```
gives 
`(fresnelc(fresnelc(x)), nan)`
but should be
`(fresnelc(x), 0)`

Similar for `fresnels`.
