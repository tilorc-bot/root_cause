# 15306: Beam module: applying load as a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15306](https://github.com/sympy/sympy/issues/15306) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2018-09-28 |
| **Updated** | 2018-09-28 |

## Body

I would like to suggest adding the feature of applying any load as a function of x regardless of its type.
Here is an example of the implementation:

```python

from sympy import *
import sympy as sm
x= sm.symbols('x')
l=5

#taylor code from : http://firsttimeprogrammer.blogspot.com/2015/03/taylor-series-with-python-and-sympy.html
def taylor(function,x0,n):
    i = 0
    p = 0
    while i <= n:
        p = p + (function.diff(x,i).subs(x,x0))/(factorial(i))*(x-x0)**i
        i += 1
    return p

# Taylor is already implemented in sympy: https://docs.sympy.org/latest/modules/series/index.html
# but I'm getting an error when trying to plot, so I'm using the already defined func.
f = x**3+x**2
t = f.series(x,l,3)*SingularityFunction(x, l, 0)
c=f-t
#plot(c,(x,0,2*l))




# Polynomial (the degree of polynomial = number of derivatives in taylor series)
f=x**4+x**3+x**2
t=taylor(f,l,degree(f,x))*SingularityFunction(x, l, 0)
c=f-t
plot(c,(x,0,2*l))


# Sinusoidal (we don't need a series, but rather simply subtracting the function)
f=-x**2*cos(x)*sin(x)**2
t=f*SingularityFunction(x, l, 0)
c=f-t
plot(c,(x,0,2*l))

# Other (we need to supply the accuracy)
# accuracy = number of derivitevs in taylor series (the higher the better and slower)
accuracy = 20
f=log(x)
t=taylor(f,l,accuracy)*SingularityFunction(x, l, 0) 

c=f-t
plot(c,(x,0,2*l))

```

![image](https://user-images.githubusercontent.com/34922526/46210513-34b6a900-c331-11e8-917b-8366c5b43584.png)
![image](https://user-images.githubusercontent.com/34922526/46210521-384a3000-c331-11e8-9672-ff9ed02902a6.png)
![image](https://user-images.githubusercontent.com/34922526/46210527-3d0ee400-c331-11e8-9ce8-c6076c4dcfca.png)

