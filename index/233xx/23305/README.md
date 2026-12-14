# 23305: pretty print Array: uses Matrix code so Equality gives warnings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23305](https://github.com/sympy/sympy/issues/23305) |
| **State** | open |
| **Labels** | `printing.pretty`, `tensor` |
| **Opened** | 2022-04-01 |
| **Updated** | 2022-04-02 |

## Body

I understand I am not supposed to put Eq inside Matrix anymore.  `Array` looks like a a reasonable choice to port my code to.  Here is an Array with a single Eq inside:
```
>>> q = Array([[Eq(x, 2*x)]])
>>> str(q)
'[[Eq(x, 2*x)]]'
```
but it fails (or rather will fail) to pretty print:
```
>>> pprint(q)

sympy/matrices/repmatrix.py:103: SymPyDeprecationWarning: 

non-Expr objects in a Matrix has been deprecated since SymPy 1.9. Use
list of lists, TableForm or some other data structure instead. See
https://github.com/sympy/sympy/issues/21497 for more info.
```

Related to #22939
