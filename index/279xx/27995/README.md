# 27995: Inconsistent/wrong result for function derivatives with Matrix argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27995](https://github.com/sympy/sympy/issues/27995) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-04-25 |
| **Updated** | 2025-04-30 |

## Body

Hello,

I get inconsistent/wrong results when calculating partial derivatives for undefined functions with a Matrix as an argument:
```python
import sympy as sp

x,y,z = sp.symbols('x y z')
p = sp.Matrix([x, y, z])
f = sp.Function("f")
r = f(p)
display(r.diff(x))
```
$$\left[\begin{matrix}\frac{\partial}{\partial \left[\begin{matrix}x \\\ y \\\ z \end{matrix}\right]} f{\left(\left[\begin{matrix} x \\\ y \\\ z\end{matrix}\right] \right)} \\\ 0 \\\ 0\end{matrix}\right]$$


This result is wrong since the partial derivative should be a scalar and not a matrix/vector. I think this is because sympy incorrectly applies the chain rule here.

If I replace the undefined function with a defined one the result is correct:
```python
import sympy as sp
x,y,z = sp.symbols('x y z')
p = sp.Matrix([x, y, z])
def f(p):
    return p[0]+p[1]+p[2]
r = f(p)
display(r.diff(x))
>> 1
```

Thank you!
