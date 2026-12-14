# 11551: Integral difference when using variable or function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11551](https://github.com/sympy/sympy/issues/11551) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-08-27 |
| **Updated** | 2019-03-13 |

## Body

With sympy 1.0, I seem to getting different results when doing an integral with respect to a function or a variable. Maybe I'm doing something wrong here but this:

```
import sympy as sy
from IPython.display import display

x,y,a,b,t = sy.var("x y a b t", real=True)
f = sy.var("f", cls=sy.Function)

I = sy.integrals.Integral(y*x/(1+sy.exp(-a*(x-b))), x)
display(I)
display(I.doit())

I = sy.integrals.Integral(y*f(t)/(1+sy.exp(-a*(f(t)-b))), f(t))
display(I)
display(I.doit())
```

Outputs this:

![image](https://cloud.githubusercontent.com/assets/1877777/18030187/6ec34478-6c62-11e6-998d-770530608538.png)

The solution of this type of integral should be:
![image](https://cloud.githubusercontent.com/assets/1877777/18030210/f43c356a-6c62-11e6-9265-c7d3f582bb82.png)

I get that this type of integral isn't supported yet, but it seems wrong that the function variant returns an answer.

