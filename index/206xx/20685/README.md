# 20685: Sympy cannot evaluate the improper integral of 2*y*exp(-x**3)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20685](https://github.com/sympy/sympy/issues/20685) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-12-28 |
| **Updated** | 2021-01-09 |

## Body

I am using Sympy 1.7.1 and am trying to evaluate this improper integral:

![image](https://user-images.githubusercontent.com/2398765/103193917-d7976c80-4918-11eb-80d3-9e0fd9be071a.png)

This is what I tried:

```python
from sympy import *

x, y = Symbol('x', real=True), Symbol('y', real=True)
f = 2 * y * exp(-x**3)
integrate(f, (x, y, oo), (y, 0, oo))
```
This returns the integral unevaluated.

Wolfram alpha is able to find the answer (1/3). See [here](https://www.wolframalpha.com/input/?i=integrate+2+*+y+*+e%5E%28-x%5E3%29+dxdy+x+%3D+y+to+infinity%2C+y+%3D+0+to+infinity).

