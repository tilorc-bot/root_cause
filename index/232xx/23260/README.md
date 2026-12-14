# 23260: Hermite normal form works in a strange way

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23260](https://github.com/sympy/sympy/issues/23260) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2022-03-20 |
| **Updated** | 2022-03-21 |

## Body

It works flipped and transposed, and this part isn't documented. It took me really really long to figure it out. 

Here's the expected result of what's commonly understood as the [Hermite normal form](https://en.wikipedia.org/wiki/Hermite_normal_form). This is the row-style HNF. Notably, [MATLAB](https://www.mathworks.com/help/symbolic/hermiteform.html) and [Sagemath](https://doc.sagemath.org/html/en/reference/matrices/sage/matrix/matrix_integer_dense.html#sage.matrix.matrix_integer_dense.Matrix_integer_dense.hermite_form) work this way. 
Input: 
`[[12, 19, 28, 34], [19, 30, 44, 53]]`
Output: 
`[[1, 0, -4, -13], [0, 1, 4, 10]]`

There's also the column-style HNF, which works like this. 
Input: 
`[[12, 19], [19, 30], [28, 44], [34, 53]]`
Output: 
`[[1, 0], [0, 1], [-4, 4], [-13, 10]]`

With Sympy, the only way to find the expected result is like this. 
Input: 
`[[34, 53], [28, 44], [19, 30], [12, 19]]`
Output: 
`[[10, -13], [4, -4], [1, 0], [0, 1]]`

That's to say I feel like using
`hermite_normal_form (Matrix (A))`
but I have to type
`np.flip (hermite_normal_form (Matrix (np.flip (A)).T).T))`

Suggestions: 
Please add the option to make it work the good way (preferably making it default) and the current behavior should be documented clearly. 
