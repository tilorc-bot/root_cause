# 13984: NumPy-lambdified matrix multiplication performs dot product on SymPy matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13984](https://github.com/sympy/sympy/issues/13984) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-01-21 |
| **Updated** | 2020-06-07 |

## Body

`NumPyPrinter` prints `MatMul` using `dot` method on the object, which is a dot product for SymPy matrices.

https://github.com/sympy/sympy/blob/2c2c4f9ab082b431b0ac72f855bbdc72200880e5/sympy/printing/pycode.py#L280-L282

```python
In [10]: x = MatrixSymbol('x', 3, 1)

In [11]: f = lambdify(x, x.T*x, ["math", "mpmath", "sympy"])

In [12]: f?
Signature: f(x)
Docstring:
Created with lambdify. Signature:

func(x)

Expression:

x.T*x

Source code:

lambda x: (x.T*x)

Imported modules:
File:      Dynamically generated function. No source code available.
Type:      function

In [13]: f(Matrix([1, 2, 3]))
Out[13]: [14]

In [14]: f = lambdify(x, x.T*x, "numpy")

In [15]: f?
Signature: f(x)
Docstring:
Created with lambdify. Signature:

func(x)

Expression:

x.T*x

Source code:

lambda x: ((x.T).dot(x))

Imported modules:
File:      Dynamically generated function. No source code available.
Type:      function

In [16]: f(Matrix([1, 2, 3]))
Out[16]: 14
```

Reported by @Shikhar1998 in #13967
