# 11396: Default colormap in plot3d

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11396](https://github.com/sympy/sympy/issues/11396) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-07-15 |
| **Updated** | 2019-03-14 |

## Body

By default, `plot3d` uses jet as a colormap. I think that SymPy should adhere to Matplotlib and use [Viridis](https://youtu.be/xAoljeRJ3lU) as a default colormap.

Even if there is not a consensus about this, `plot3d` should have an option (as an optional argument or keyword argument maybe) to change the colormap. Right now, the change can be done with the [code provided below](http://stackoverflow.com/a/38399266/3358223). But it should be easier than that.

```
from sympy import symbols
from sympy.plotting import plot3d
from sympy.plotting.plot import unset_show

unset_show()

x, y = symbols('x y')
monkey_saddle = x**3 - 3*x*y**2
p = plot3d(monkey_saddle)

p._backend.ax.collections[0].set_cmap("RdYlBu_r")
```

