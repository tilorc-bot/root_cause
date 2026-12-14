# 26619: Simplify not applying to Piecewise args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26619](https://github.com/sympy/sympy/issues/26619) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-05-22 |
| **Updated** | 2024-05-22 |

## Body

I have an integral that ended up with some odd results using integrals with single limits that wouldn't simplify. Manually reproducing some of the simpler parts, I was able to reproduce this.
```py
i=sympy.Piecewise((sympy.Integral(1,(o,0))-sympy.Integral(1,(o,x)),x<0),(sympy.Integral(1,(x))-sympy.Integral(1,(o,0)),True))
display(i)
display(sympy.simplify(i).refine())

```
(I'm using a Jupyter notebook, hence the `display()`)

The raw piecewise is:

$$\begin{cases} \int\limits^{0} 1\, do - \int\limits^{x} 1\, do & \text{for}\: x < 0 \\\\ \int 1\, dx - \int\limits^{0} 1\, do & \text{otherwise} \end{cases}$$

The simplified/refined result is the same:

$$\begin{cases} \int\limits^{0} 1\, do - \int\limits^{x} 1\, do & \text{for}\: x < 0 \\\\ \int 1\, dx - \int\limits^{0} 1\, do & \text{otherwise} \end{cases}$$

However, manually applying simplify to the args gives a meaningful result:
* `i.args[0][0].simplify()` = $x$
* `i.args[1][0].simplify()` = $-x$
