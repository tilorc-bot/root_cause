# 24314: can't simplify expression variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24314](https://github.com/sympy/sympy/issues/24314) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-11-26 |
| **Updated** | 2022-11-26 |

## Body

Hello all,

When I use this code

```
from sympy import *
w0,w1,w2 = symbols('w0,w1,w2',real=False)
y,a = symbols('y,a',real=True)

test = y*exp(w1*exp(a*w0)/(exp(a*w0) + 1)) + (y - 1)*exp(w1*exp(a*w0)/(exp(a*w0) + 1) + w2*exp(w1*exp(a*w0)/(exp(a*w0) + 1))/(exp(w1*exp(a*w0)/(exp(a*w0) + 1)) + 1))
simplify(test)
```
![Screenshot from 2022-11-26 22-21-59](https://user-images.githubusercontent.com/40694487/204109468-4544ab62-bc70-4498-8498-51b41311fb1d.png)

we can see that we can divide the expression by  `exp(w1*exp(a*w0)/(exp(a*w0) + 1))`
but when I try to simplify
```
simplify(test / exp(w1*exp(a*w0)/(exp(a*w0) + 1)))
```
It gets 
![Screenshot from 2022-11-26 22-26-31](https://user-images.githubusercontent.com/40694487/204109609-907622d8-fa34-41a3-9c77-1efca3c410b7.png)

Do you know how to do ?
Do I have done something wrong ?

Thanks a lot !

