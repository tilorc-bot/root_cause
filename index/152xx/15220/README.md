# 15220: deprecate Derivative.variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15220](https://github.com/sympy/sympy/issues/15220) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2018-09-12 |
| **Updated** | 2024-09-19 |

## Body

If #15049 makes it into master, consider the following as a vote for deprecation
```
    @property
    def variables(self):
        # TODO: deprecate?  YES, make this 'enumerated_variables' and
        #       name _wrt_variables as variables
        # TODO: support for `d^n`?
```
In Lambda and Integral, variables means 'the variables of the function or of integration'
```python
>>> Lambda((x, y), x + y).variables
(x, y)
>>> Integral(f(x),x,y).variables
[x, y]
```
But in Derivative it means the enumerated list of variables *ignoring those with symbolic count*:
```python
>>> Derivative(f(x, y), x, (y, 2)).variables
(x, y, y)
>>> Derivative(f(x, y), x, (y, n)).variables
(x,)
```

In #15049 I made the symbolic case raise an error and direct the user to use the added `_wrt_variables` method.
```python
>>> Derivative(f(x,y),x,(y,n)).variables
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\core\function.py", line 1578, in variables
    _wrt_variables.'''))
TypeError:
Cannot give expansion for symbolic count. If you just want a list of
all variables of differentiation, use _wrt_variables.
```
