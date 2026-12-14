# 18247: Problems with the y-axis in  sympy.plot

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18247](https://github.com/sympy/sympy/issues/18247) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-01-06 |
| **Updated** | 2023-03-15 |

## Body

```py
from sympy import symbols
from sympy.plotting import plot
symbols('y')
exp= y**2+8
plot(exp, (y, -5, 5))
```
Gives
![image](https://user-images.githubusercontent.com/44469195/71823112-ca91c580-3096-11ea-92c4-917564eaa952.png)
Here it would be nice, to have the y axis cross the 0, because the 20 looks a little untidy.
I tried it to solve it with `axis_center`
```py
from sympy import symbols
from sympy.plotting import plot
symbols('y')
exp= y**2+8
plot(exp, (y, -5, 5), axis_center= (0,0))
```
However, here the y-axis does not reach until 0.
![image](https://user-images.githubusercontent.com/44469195/71823150-db423b80-3096-11ea-99f8-81483ed67aac.png)
Maybe a bug :thinking: 
