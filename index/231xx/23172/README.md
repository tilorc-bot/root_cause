# 23172: failback method failed using plot_parametric()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23172](https://github.com/sympy/sympy/issues/23172) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2022-02-26 |
| **Updated** | 2022-02-26 |

## Body

I'm a new user to SymPy (but a seasoned Python dev)... so this may be an actual error or misuse by this noob.  Got this error with "**Please report this as a bug.**":

`.../python3.7/site-packages/sympy/plotting/experimental_lambdify.py:193: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.`

My code:

```
print("solved_Vertex_x:", solved_Vertex_x)
print("solved_Vertex_y:", solved_Vertex_y)

from sympy.plotting import plot_parametric
plot_parametric((Vertex_x, Vertex_y, (A, -2, 2)))
```
where
```
solved_Vertex_x: (3*A - 1)/(6*A)
solved_Vertex_y: -2*A + 4/3 - (3*A - 1)**2/(36*A)
```

So... there is almost certainly some hyperbolic behavior on this interval.

Version info:
+ SymPy '1.9'
+ Python 3.7.5
+ Ubuntu 18.04



