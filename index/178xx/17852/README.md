# 17852: ZeroDivisionError when plotting 1/(x+y) with plot3d

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17852](https://github.com/sympy/sympy/issues/17852) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2019-11-05 |
| **Updated** | 2019-12-10 |

## Body

Call plot3d from sympy.plotting with the follwoing expression:

Mul(Integer(1),Pow(Add(Symbol('x'),Symbol('y')),Integer(-1)))

Get ZeroDivisionError: float division by zero

The full stack trace follows:

File "C:\Users\roman\AppData\Local\Programs\Python\Python36\lib\site-packages\sympy\plotting\plot.py", line 950, in process_series
    x, y, z = s.get_meshes()
  File "C:\Users\roman\AppData\Local\Programs\Python\Python36\lib\site-packages\sympy\plotting\plot.py", line 792, in get_meshes
    return (mesh_x, mesh_y, f(mesh_x, mesh_y))
  File "C:\Users\roman\AppData\Local\Programs\Python\Python36\lib\site-packages\sympy\plotting\experimental_lambdify.py", line 161, in __call__
    results = self.vector_func(*args)
  File "C:\Users\roman\AppData\Local\Programs\Python\Python36\lib\site-packages\numpy\lib\function_base.py", line 1972, in __call__
    return self._vectorize_call(func=func, args=vargs)
  File "C:\Users\roman\AppData\Local\Programs\Python\Python36\lib\site-packages\numpy\lib\function_base.py", line 2048, in _vectorize_call
    outputs = ufunc(*inputs)
  File "C:\Users\roman\AppData\Local\Programs\Python\Python36\lib\site-packages\sympy\plotting\experimental_lambdify.py", line 317, in __call__
    return self.lambda_func(*args, **kwargs)
  File "<string>", line 1, in <lambda>
ZeroDivisionError: float division by zero





