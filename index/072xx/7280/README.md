# 7280: Plotting Module for f(x)/g(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7280](https://github.com/sympy/sympy/issues/7280) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-03-16 |
| **Updated** | 2019-04-08 |

## Body

The plotting module does not seem to currently take care of the points of discontinuity of f(x) and g(x) while plotting the graph.

E.g: f(x)=1/x , g(x)=1/(x**2)
![image](https://f.cloud.github.com/assets/5628798/2430676/e57def3c-acfc-11e3-89e7-4408654bc682.png)
Also the singularities are not taken care of, while plotting , resulting in such graphs:
f(x) = 1/x
![image](https://f.cloud.github.com/assets/5628798/2430681/69de7abc-acfd-11e3-8547-d89e3919daa4.png)
Should we not use 'ylim' under such conditions to plot proper graphs?
![image](https://f.cloud.github.com/assets/5628798/2430702/5725e3ea-acff-11e3-9748-95613806ccdf.png)

