# 16965: plotting a discrete function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16965](https://github.com/sympy/sympy/issues/16965) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2019-06-04 |
| **Updated** | 2019-07-08 |

## Body

I tried plotting
```
self.getEquation = self.dutyCycle * Sum(((2/(n*pi))*sin(pi*n*self.dutyCycle) * cos(2*pi*n*t/self.period)), (n, 1, 2))
signalPlot = plot(self.getEquation)
signalPlot.show()

```
`UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.`
