# 24359: Piecewise is always assumed to be scalar during code generation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24359](https://github.com/sympy/sympy/issues/24359) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2022-12-09 |
| **Updated** | 2022-12-10 |

## Body

Example code:
```python
from sympy import Matrix, MatrixSymbol, Piecewise, ccode, Symbol

x = Symbol('x')
M = MatrixSymbol('M', 2, 1)

f = Piecewise(
    (Matrix([[1], [1]]), x >= 0),
    (Matrix([[0], [0]]), True),
)

# Can assign Matrix to MatrixSymbol
print(ccode(Matrix([[1], [1]]), assign_to=M))

# Cannot assign Piecewise containing Matrix to MatrixSymbol
print(ccode(f, assign_to=M))
```

I expected it to generate code like this:
```c
if (x >= 0) {
    M[0] = 1;
    M[1] = 1;
} else {
    M[0] = 0;
    M[1] = 0;
}
```

Instead I get 
```
Traceback (most recent call last):
  File "sympy_piecewise_scalar.py", line 15, in <module>
    print(ccode(f, assign_to=M))
  File "[...]\lib\site-packages\sympy\printing\codeprinter.py", line 741, in ccode
    return c_code_printers[standard.lower()](settings).doprint(expr, assign_to)
  File "[...]\lib\site-packages\sympy\printing\codeprinter.py", line 152, in doprint
    expr = _handle_assign_to(expr, assign_to)
  File "[...]\lib\site-packages\sympy\printing\codeprinter.py", line 149, in _handle_assign_to
    return Assignment(assign_to, expr)
  File "[...]\lib\site-packages\sympy\codegen\ast.py", line 416, in __new__
    cls._check_args(lhs, rhs)
  File "[...]\lib\site-packages\sympy\codegen\ast.py", line 452, in _check_args
    raise ValueError("Cannot assign a scalar to a matrix.")
ValueError: Cannot assign a scalar to a matrix.
```

Using sympy 1.11.1, Python 3.9.15 on Windows using Miniconda3.

Is there a workaround?
