# 11354: Simple sympy integration does not complete

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11354](https://github.com/sympy/sympy/issues/11354) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2016-07-07 |
| **Updated** | 2019-03-14 |

## Body

from **future** import division

from sympy import *
import numpy as np
import matplotlib.pyplot as pl
from sympy import init_printing
init_printing()
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
# Management functions clear all variables and close all figures

import os
clear = lambda: os.system('cls')
clear()
pl.close('all')

print('Example 12 - centroid and MOI')
print('---------------------------------------------------------')
# define independent variables

x = Symbol('x')  # symbolic variables
# the limits of integration

xa = 1
xb = 3
# the functions V = u_i + v_j

y1 = 0.5 -2_x + 4_sqrt(x) # upper curve
y2 = 5 + 2_cos(2_x)      # lower curve
print('y1(x) = ',y1)
print('y2(x) = ',y2)
# Area and centroid calculation

da = y2 - y1
ym = y1 + da/2

area = integrate(da,(x,xa,xb)); # dx is understood
print('\nArea : ',area.evalf()) 

Qy = integrate(da_x,(x,xa,xb))
Qx = integrate(da_ym,(x,xa,xb))
xc = Qy/area
yc = Qx/area

print('Qy : ',Qy.evalf()) 
print('Qx : ',Qx.evalf()) 
print('xc : ',xc.evalf()) 
print('yc : ',yc.evalf()) 
# MOI calculation

MOIy = integrate(x**2_da,(x,xa,xb))  # x_squared_da
MOIx = integrate(da*ym**2,(x,xa,xb)) #da times ym_squared
MOIyc = MOIy - area_xc__2;
MOIxc = MOIx - area_yc**2;
print(MOIyc)

