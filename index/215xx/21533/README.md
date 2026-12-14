# 21533: Multiple integrate problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21533](https://github.com/sympy/sympy/issues/21533) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2021-05-28 |
| **Updated** | 2021-06-13 |

## Body

![ssmrp](https://user-images.githubusercontent.com/84957780/119941579-c340c400-bfcb-11eb-9c35-bdff5a0d9b76.jpg)

Hello ! I'm new to using sympy and python. 
I'm trying to solve a multiple integrate problem include 2 variables.
But there are some TypeError and I don't know how to solve this.
```
#Codes
from sympy import *
init_printing()


z1 = symbols('z1')
z2 = symbols('z2')
I = integrate(exp(-0.5*(((-1/z1)+1.39)**2+((-1/z2)+1.23)**2))*(1/(z1**2))(1/(z2**2)),(z1,0,1),(z2,0,1))
print (I)

#results
PS C:\Users\6241\Documents\python\ssmrp> python inte.py
Traceback (most recent call last):
  File "C:\Users\6241\Documents\python\ssmrp\inte.py", line 9, in <module>
    I = integrate(exp(-0.5*(((-1/z1)+1.39)**2+((-1/z2)+1.23)**2))*(1/(z1**2))(1/(z2**2)),(z1,0,1),(z2,0,1))
TypeError: 'Pow' object is not callable
```

Thank you for your helps!!


