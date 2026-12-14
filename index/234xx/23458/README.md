# 23458: `pycode` gives wrong code when using `sympy.codegen.ast.Assignment` with a `Piecewise` expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23458](https://github.com/sympy/sympy/issues/23458) |
| **State** | open |
| **Labels** | `codegen`, `functions.elementary.piecewise` |
| **Opened** | 2022-05-03 |
| **Updated** | 2022-05-07 |

## Body

Consider the following Minimium Working Example:

```python
>>> from sympy import *
>>> from sympy.codegen.ast import Assignment
>>> from sympy.abc import x
>>> y = Piecewise((sin(x), x > pi/2), (cos(x), x > pi), (1, True))
>>> print(pycode(y))
((math.sin(x)) if (x > (1/2)*math.pi) else (math.cos(x)) if (x > math.pi) else (1))
>>> assg_code = pycode(Assignment(var('z'), y))
>>> print(assg_code)
((z = math.sin(x)) if (x > (1/2)*math.pi) else (z = math.cos(x)) if (x > math.pi) else (z = 1))
>>> exec(assg_code)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<string>", line 1
    ((z = math.sin(x)) if (x > (1/2)*math.pi) else (z = math.cos(x)) if (x > math.pi) else (z = 1))
      ^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

Observations:

1. `pycode` produces correct output for a `Piecewise` expression using ternary `if-else`.
2. Unlike, `fcode` and `ccode`, `pycode` does not have an `assign_to` argument that can assign the code corresponding to a Piecewise expression to a variable.
3. So I tried to use the `Assignment` node from `sympy.codegen.ast`.
4. But it produces a code that has a syntax error.

Possible solutions:
1. In the above example the correct output from `pycode` should be 
```python
z = (math.sin(x)) if (x > (1/2)*math.pi) else (math.cos(x)) if (x > math.pi) else (1)
```
2. Other alternative is to support an `assign_to` argument for `pycode` function.


