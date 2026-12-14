# 25632: sympy.simplify.fu.TR8 (used in trigsimp) seems to ignore non-commutativity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25632](https://github.com/sympy/sympy/issues/25632) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-06 |
| **Updated** | 2023-09-07 |

## Body

Example:
```
from sympy import *                   # version: 1.12
from sympy.simplify.fu import TR8     # specific trig-simplification
from sympy.physics.quantum import HermitianOperator
```
now either
```
O, H = symbols("O H", commutative=False)
```
or alternatively
```
O = HermitianOperator("O")
H = HermitianOperator("H")
```
```
θ = symbols("θ", real=True)

expr =  sin(θ/2)*cos(θ/2)*H*O - sin(θ/2)*cos(θ/2)*O*H 
print(TR8(expr))
print(expr.args[1])
print(TR8(expr.args[1]))
```
outputs:
```
0
-sin(θ/2)*cos(θ/2)*O*H
-sin(θ)*H*O/2
```
Expected result instead of `0`: `sin(θ)/2 * (H*O - O*H)` or equivalent result. (probably in expanded form)
and for the last output ```H*O``` should not be flipped

Interestingly, `TR8(H*O-O*H)` gives correct result (no change).
