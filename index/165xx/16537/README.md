# 16537: Plotting geometrical identities using plotting module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16537](https://github.com/sympy/sympy/issues/16537) |
| **State** | open |
| **Labels** | `geometry`, `plotting` |
| **Opened** | 2019-04-02 |
| **Updated** | 2019-08-19 |

## Body

Plotting module currently is capable of plotting geometries like line, circle and ellipse as described [here](https://docs.sympy.org/latest/modules/plotting.html#plotting-geometric-entities) in the documentation.
But I am not able to get the output.
```
In [1]: p = Plot(axes='label_axes=True')

In [2]: c = Circle(Point(0,0), 1)

In [3]: t = c.tangent_line(c.random_point())

In [4]: p[0] = c

In [5]: p[1] = t
```
Do we have to use `p.show()` after this or something else that has to be done here?
Since `p.show()` produces an error here.

ping @Krastanov @moorepants 
