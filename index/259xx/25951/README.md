# 25951: plot_parametric legend raises error when using Piecewise functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25951](https://github.com/sympy/sympy/issues/25951) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2023-12-04 |
| **Updated** | 2024-03-01 |

## Body

Issue encountered in sympy version 1.11.1, python version 3.11.5

Running the following code produces a plot of the simple piecewise function a:

```
import sympy as sp

t = sp.symbols('t'  ,real=True)
a  = sp.Piecewise((1,sp.And(t >= 0,t < 1)),(0,True))

line=  (t,a,(t,0,10))
p  = sp.plot_parametric(line, legend=False)
```

However, setting the legend value in the plot function to True, i.e. 

`p  = sp.plot_parametric(line, legend=True)` 

gives a very long error message which notably ends with 
```

  File ~\anaconda3\Lib\site-packages\matplotlib\mathtext.py:247 in _parse_cached
    box = self._parser.parse(s, fontset, fontsize, dpi)

  File ~\anaconda3\Lib\site-packages\matplotlib\_mathtext.py:1995 in parse
    raise ValueError("\n" + ParseException.explain(err, 0)) from None

ValueError: 
\left( t, \  \begin{cases} 1 & \text{for}\: t \geq 0 \wedge t < 1 \\0 & \text{otherwise} \end{cases}\right)
             ^
ParseSyntaxException: Expected '\\right', found '\'  (at char 13), (line:1, col:14)

<Figure size 432x288 with 1 Axes>

```
it seems to me that this is due to a bug in the part of the code that is supposed to prepare the function description for the legend when describing piecewise functions. 



