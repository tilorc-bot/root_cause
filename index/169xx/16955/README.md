# 16955: Incorrect printing of non-evaluated multiplication with negative number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16955](https://github.com/sympy/sympy/issues/16955) |
| **State** | open |
| **Labels** | `printing`, `printing.latex` |
| **Opened** | 2019-06-03 |
| **Updated** | 2021-01-22 |

## Body

This expression:
```python
Mul(a, b, evaluate=False)
```
will be incorrectly represented by repr(), srepr() and latex() when `a` is a negative number (either integer or float).

Examples:
```python
>>> expr = Mul(-2, 5, evaluate=False)
>>> 
>>> repr(expr) # expecting '-2*5'
'-10'
>>> srepr(expr) # expecting 'Mul(Integer(-2), Integer(5))'
'Mul(Integer(-1), Integer(2), Integer(5))'
>>> # this is definitely wrong because:
... expr.args
(-2, 5)
>>> 
>>> latex(expr)
'- 10'
>>> 
>>> # but... on my plain console (ie no IPython):
... init_printing()
>>> expr
-2⋅5
```

Tested under SymPy 1.4 with Python 3.8.0a2.
