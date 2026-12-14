# 11052: Matrix expressions returned by trigsimp are printed incorrectly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11052](https://github.com/sympy/sympy/issues/11052) |
| **State** | open |
| **Labels** | `matrices`, `simplify` |
| **Opened** | 2016-04-26 |
| **Updated** | 2019-03-17 |

## Body

This issue seems like it is caused by a strange interaction between sympy matrices, trigsimp, and pretty printing. Consider the following code snippet:

```
import sympy
import sympy.matrices
import sympy.physics
import sympy.physics.mechanics
import sympy.physics.mechanics.functions

sympy.physics.mechanics.functions.mechanics_printing(use_latex="mathjax", latex_mode="equation")

t  = sympy.Symbol("t")
a = sympy.physics.mechanics.dynamicsymbols("a")
b = sympy.physics.mechanics.dynamicsymbols("b")

f          = sympy.cos(a)*sympy.cos(b)
f_dot      = f.diff(t)
f_dot_simp = sympy.trigsimp(f_dot)

F          = sympy.Matrix( [f] )
F_dot      = F.diff(t)
F_dot_simp = sympy.trigsimp(F_dot)

print f
print f_dot
print f_dot_simp
print
print F
print F_dot
print F_dot_simp
```

This code snippet prints the following console output:

```
cos(a(t))*cos(b(t))
-sin(a(t))*cos(b(t))*Derivative(a(t), t) - sin(b(t))*cos(a(t))*Derivative(b(t), t)
-sin(a(t))*cos(b(t))*Derivative(a(t), t) - sin(b(t))*cos(a(t))*Derivative(b(t), t)

Matrix([[cos(a(t))*cos(b(t))]])
Matrix([[-sin(a(t))*cos(b(t))*Derivative(a(t), t) - sin(b(t))*cos(a(t))*Derivative(b(t), t)]])
Matrix([[-(sin(a(t))*cos(b(t))*Derivative(a(t), t) + sin(b(t))*cos(a(t))*Derivative(b(t), t))]])
```

Notice that this console output is all correct, but notice that the matrix expression `F_dot_simp` is simplified differently than the scalar expression `f_dot_simp`. However, when these expressions are (pretty) printed in an IPython notebook, we get the following output:

![image](https://cloud.githubusercontent.com/assets/2341965/14809402/a449847c-0b41-11e6-8932-f7d47de10cc9.png)

![image](https://cloud.githubusercontent.com/assets/2341965/14809419/c4731092-0b41-11e6-8c2e-db50d91f2809.png)

Notice that the scalar expressions are printed correctly. However, interestingly, the trigsimp'd matrix expression is printed incorrectly, in a way that changes its meaning.

