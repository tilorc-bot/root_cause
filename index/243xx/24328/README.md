# 24328: use trigsimp on solutions when trig function are involved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24328](https://github.com/sympy/sympy/issues/24328) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2022-11-30 |
| **Updated** | 2022-11-30 |

## Body

```python
>>> solve([cos(x)-Rational(8,17),cos(y)-Rational(4,5),cos(x+y)-z])
[{x: -acos(8/17) + 2*pi, y: -acos(4/5) + 2*pi, z: cos(acos(4/5) + acos(8/17))},
{x: -acos(8/17) + 2*pi, y: acos(4/5), z: cos(-acos(4/5) + acos(8/17))},
{x: acos(8/17), y: -acos(4/5) + 2*pi, z: cos(-acos(4/5) + acos(8/17))},
{x: acos(8/17), y: acos(4/5), z: cos(acos(4/5) + acos(8/17))}]
>>> [d[z] for d in _]
[cos(acos(4/5) + acos(8/17)), cos(-acos(4/5) + acos(8/17)), cos(-acos(4/5) + acos(8/17)), cos(acos(4/5) + acos(8/17))]
>>> [trigsimp(i) for i in _]
[-13/85, 77/85, 77/85, -13/85]
```
It seems like a call to `trigsimp` would be worthwhile when solving equations involving trig functions.

(I also wonder if a `quadrant` function that would return 1, 2, 3, 4 given an angle would be a useful "battery": `quadrant = lambda x: int(x*2/pi) + 1`.)
