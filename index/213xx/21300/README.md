# 21300: Plotting - Improve the custom labelling capability

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21300](https://github.com/sympy/sympy/issues/21300) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-04-12 |
| **Updated** | 2021-04-22 |

## Body

Whenever two expressions are being plotted with the same plot command, a string representation of the expression is automatically generated:

```
expr1 = (cos(x) + sin(x * pi / 4)) * exp(-x**2 / 20)
expr2 = cos(x)
p = plot(expr1, expr2, legend=True)
```

For long expression, this is quite inconvenient as the legend will eventually cover the plot. At the moment, it is possible to change the label with the following:

```
p._series[0].label = "a"
p._series[1].label = "b"
p.show()
``` 

However, this is unnecessary complicated as it requires two steps/multiple commands to get a single plot. Ideally, something similar to the following would be much appreciated:

```
plot((expr1, "a"), (expr2, "b"), legend=True)
```
