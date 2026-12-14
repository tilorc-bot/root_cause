# 7326: Computing jacobian with Deferred vector

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7326](https://github.com/sympy/sympy/issues/7326) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2014-03-22 |
| **Updated** | 2019-04-08 |

## Body

Computing the jacobian with a DeferredVector like this :

X = sy.DeferredVector('X')
R = sy.Matrix(nvar,1, lambda i,j: get_residual(X, i, j))
J = R.jacobian(X)

leads to an error : TypeError: Data type not understood

( The complete error is here : https://gist.github.com/anonymous/9711535 )

A working solution indicated on the irc chan is to use : 
J = R.jacobian([X[i] for i in range(nvar)])

However, this is not a natural solution, since X is already supposed to be a vector.
Would it be possible to accept the first syntex ?

Thank you.

