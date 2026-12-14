# 21751: lambdify produces incorrect results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21751](https://github.com/sympy/sympy/issues/21751) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-07-15 |
| **Updated** | 2021-08-10 |

## Body

I think there is an error somewhere within `lambdify`. Here is an example code, comparing the output of `lambdify` with the one produced by the `experimental_lambdify` module (from sympy.plotting). I also printed the content of the lambda functions.

According to [wolfram alpha](https://www.wolframalpha.com/input/?i=imag%28sqrt%28-x%29%29), the correct result is given by `experimental_lambdify`.

```python
import matplotlib.pyplot as plt
import numpy as np
from sympy import im, sqrt, symbols, lambdify
from sympy.plotting.experimental_lambdify import lambdify as lam

x = symbols("x")
expr = im(sqrt(-x))
f1 = lambdify([x], expr)
f2 = lam([x], expr)

xx = np.linspace(-10, 10)
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)
ax.plot(xx, f1(xx), label="lambdify")
ax.plot(xx, [f2(t) for t in xx], label="lam")
plt.legend()
plt.show()

import inspect
print(inspect.getsource(f1))
print(f2.lambda_func.eval_str)

# def _lambdifygenerated(x):
#    return ((real(x)**2 + imag(x)**2)**(1/4)*sin((1/2)*arctan2(-imag(x), -real(x))))

# lambda x0 : ( ((re(x0)).evalf()**2 + (im(x0)).evalf()**2)**(1/4)*cmath.sin((atan2(-(im(x0)).evalf(), -(re(x0)).evalf())).evalf()/2) )
```

![Figure 3(1)](https://user-images.githubusercontent.com/9921777/125817594-ac7863f2-d638-472d-af84-6d7bc415a117.png)

