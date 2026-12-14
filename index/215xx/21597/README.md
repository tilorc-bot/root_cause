# 21597: TypeError/AttributeError on transposing expression before differentiating

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21597](https://github.com/sympy/sympy/issues/21597) |
| **State** | open |
| **Labels** | `matrices.expressions`, `tensor` |
| **Opened** | 2021-06-10 |
| **Updated** | 2021-06-10 |

## Body

```
# sanity check : weird!

m = symbols('m')
u = MatrixSymbol('u', m, 1)
r_bar = u.applyfunc(Function('phi'))
W = MatrixSymbol('W', m, m)

diff((u - W * r_bar), u)
diff((u - W * r_bar).T, u)
Derivative((u - W * r_bar).T, u).doit()
```
I get weird behavior from running the bottom-most lines. The first one works and returns the appropriate result. The second one returns a weird error:
TypeError: unsupported operand type(s) for *: 'ImaginaryUnit' and 'PermuteDims'
The last one even gets us into different trouble of:
AttributeError: 'PermuteDims' object has no attribute 'as_coeff_mmul'

Does that make sense somehow? Surprisingly, if the expression is part of a larger expression, it works again. Also, why do the outputs of diff and Derivative .doit() differ?
