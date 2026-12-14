# 28120: symbolic array times the zero vector is not zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28120](https://github.com/sympy/sympy/issues/28120) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-06-06 |
| **Updated** | 2025-07-31 |

## Body

Hey when I run the commands 
`A = sp.zeros(1,3)`
`B = sp.MatrixSymbol('t1', 3, 1)`
`C = A@B`
`print(C)`

I get the result 
`Matrix([[0, 0, 0]])*t1`

I want to get 
`Matrix([[0]])`

I can't simplify 

