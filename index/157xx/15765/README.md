# 15765: Sympy does not apply series function to matrix elements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15765](https://github.com/sympy/sympy/issues/15765) |
| **State** | open |
| **Labels** | `matrices`, `series` |
| **Opened** | 2019-01-10 |
| **Updated** | 2024-03-14 |

## Body

When working with MutableDenseMatrix, I've found that applying directly the series function on the object does not work and does not rise any error. Evenmore if you apply the series function on each element of the matrix indepently (using a for loop or just on one element) does not work either. 

**This does not work:**

`B[0,0] = sp.series(B[0,0], x = epsilon,n=4)`

Converting first the sympy expression into a string and then converting it again into a sympy expression does work.

**This Works:**
        
`expr = str(B[0,0])`

`element = sp.sympify(expr) ` 

`B[0,0] = sp.series(element, x = epsilon,n=4)`
