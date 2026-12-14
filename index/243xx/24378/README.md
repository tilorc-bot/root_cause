# 24378: dsolve crashing the kernel

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24378](https://github.com/sympy/sympy/issues/24378) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-12-12 |
| **Updated** | 2022-12-12 |

## Body

I have some code that is trying to simulate a bouncing ball thrown from height x0 with velocity v0. It is creating and solving the correct differential equation for this and mostly it works.

However, if I change some of the constants in the diff equation is crashes the kernel. When I check the solution with other programs it produces a valid answer so I think it is a weird and unusual problem with Sympy or dsolve.

This is the working code screen snip. If you change c to be = 0.4 ( or anything < 0.5) it locks the kernel.
![image](https://user-images.githubusercontent.com/103869042/207160586-81a9f5c5-4b87-4588-a1b6-dbd6abae8565.png)

This is to show there should be a solution for c=0.4

![image](https://user-images.githubusercontent.com/103869042/207161870-21f227f9-a3ce-46bc-892d-6e451792e789.png)


Code as follows

"""Function designed to simulate the first bounce of a ball, startign at x0 with initial
velocity v0 and graph the results.

This code works with c = 0.5 but if you make it 0.2 or smaller it crashes

"""

import sympy as sy
import numpy as np

x = sy.Function('x')
#t:time, c:damping, m:mass, k:spring constant,h:driving function (gravity=mg) 
t,c,m,k,h,g = sy.symbols('t c m k h g')

f=x(t)

x0=10
v0 = 0

sd = {c:sy.Rational(0.5), m:sy.Rational(1.0), k:sy.Rational(10.0),g:sy.Rational(-980/100) }
h=(m*g) 

edo = sy.Eq(m*f.diff(t,2) + c*f.diff(t,1)+k*f, h) 

edo=edo.subs(sd)

sy.pprint(edo.n(4))

sol = sy.dsolve(edo, f, ics={f.subs(t, 0):x0, f.diff(t).subs(t,0):v0})

print(sol.rhs.n(3))

sy.plot(sol.rhs,(t,0,2.5))

