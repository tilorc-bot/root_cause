# 16444: Evaluating some integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16444](https://github.com/sympy/sympy/issues/16444) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-03-25 |
| **Updated** | 2019-03-26 |

## Body

I'm looking at [this blog post](https://thingwy.blogspot.com/2015/07/maxima-versus-mathematica-should-i-go.html) comparing Mathematica to Maxima. It shows some examples where Mathematica provides more support. I tried one in sympy, it doesn't evaluate.

```python
In [24]: x = sympy.symbols('x', positive=True)             
                                                                                                                                                                                                                                            
In [40]: sympy.Integral(1/(x**2-x**3)**(sympy.sympify('1/3')),(x,0,1)).doit()                                                                                                                                                                                                                          
Out[40]: Integral(1/(x**(2/3)*(-x + 1)**(1/3)), (x, 0, 1))


```
