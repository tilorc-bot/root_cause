# 22075: Weird behaviour setting non-integral variable to extended_real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22075](https://github.com/sympy/sympy/issues/22075) |
| **State** | open |
| **Labels** | `assumptions`, `integrals` |
| **Opened** | 2021-09-11 |
| **Updated** | 2021-11-23 |

## Body

While investigating the "hang" in #21985, the following came up as a potential reason:
```
from sympy import *
mu1, mu2 = symbols('mu1 mu2', real=True)
sigma1, sigma2 = symbols('sigma1 sigma2', positive=True)
a, b, c = symbols('a b c', real=True)
x = Symbol('x')
y = Symbol('y')
i1 = Integral(sqrt(2)*(-a*mu2 + a*y - mu1 + x)**2*exp(-(-mu1 + x)**2/(2*sigma1**2))/(2*sqrt(pi)*sigma1), (x, -oo, oo)).doit()
y = Symbol('y', extended_real=True)
i2 = Integral(sqrt(2)*(-a*mu2 + a*y - mu1 + x)**2*exp(-(-mu1 + x)**2/(2*sigma1**2))/(2*sqrt(pi)*sigma1), (x, -oo, oo)).doit()
```

i1 is
![image](https://user-images.githubusercontent.com/8114497/132977279-c6791009-d61f-4ba1-9b22-0f1e4d7d5567.png)

i2 is 
![image](https://user-images.githubusercontent.com/8114497/132977273-9f6f03bc-4e50-4cb7-b68c-c211e648e5df.png)

So changing the assumptions on the constant y in 
![image](https://user-images.githubusercontent.com/8114497/132977268-bfe14d70-dff5-48bd-8ba7-f4fd745300df.png)
makes the result explode...
