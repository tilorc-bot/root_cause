# 19098: Make plot API to work directly with axis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19098](https://github.com/sympy/sympy/issues/19098) |
| **State** | open |
| **Labels** | `Enhancement`, `plotting` |
| **Opened** | 2020-04-10 |
| **Updated** | 2020-04-15 |

## Body

I think that a lot of plotting API can be redone by making functions that take matplotlib `Axes` and operates in-place to `Axes` to append the data points and options to work with existing matplotlib instsance, rather than building the plot from scratch.

And we may need stuff more corresponding to the matplotlib object-oriented API than pyplot API, https://matplotlib.org/api/index.html#the-object-oriented-api.

However, this can still be tricky to supersede all the options that matplotlib have. For example, plotting API can often have parametric color specifications. And if that is available in some plotting API, it should have match with sympy functions or geometric primitives.

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')

def mpl_axes_plot(axes, expr, xrange, **kwargs):
    x, start, stop = xrange
    func = lambdify(x, expr)
    x = np.linspace(start, stop, 1000)
    y = func(x)
    return axes.plot(x, y, **kwargs)


fig, ax = plt.subplots()
mpl_axes_plot(ax, sin(x), (x, -5, 5))
mpl_axes_plot(ax, cos(x), (x, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991777-b0bfbd00-7b74-11ea-81a6-160af4574275.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')

def mpl_axes_step(axes, expr, xrange, **kwargs):
    x, start, stop, step = xrange
    func = lambdify(x, expr)
    x = np.arange(start, stop, step)
    y = func(x)
    return axes.step(x, y, **kwargs)

fig, ax = plt.subplots()
mpl_axes_step(ax, sin(x), (x, -5, 5, 0.5))
mpl_axes_step(ax, cos(x), (x, -5, 5, 0.5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991799-bcab7f00-7b74-11ea-8f1f-162d72e8f25b.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')

def mpl_axes_fill_between(axes, expr1, expr2, xrange, **kwargs):
    x, start, stop = xrange
    func1 = lambdify(x, expr1)
    func2 = lambdify(x, expr2)
    x = np.linspace(start, stop, 1000)
    y1 = func1(x)
    y2 = func2(x)
    return axes.fill_between(x, y1, y2, **kwargs)

fig, ax = plt.subplots()
mpl_axes_fill_between(ax, sin(x), cos(x), (x, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991828-d056e580-7b74-11ea-9ffb-056e87f7c253.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')

def mpl_axes_stem(axes, expr, xrange, **kwargs):
    x, start, stop, step = xrange
    func = lambdify(x, expr)
    x = np.arange(start, stop, step)
    y = func(x)
    return axes.stem(x, y, use_line_collection=True, **kwargs)

fig, ax = plt.subplots()
mpl_axes_stem(ax, sinc(x), (x, -10, 10, 0.5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991853-e1075b80-7b74-11ea-9bdf-d316fa578da1.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')
y = Symbol('y')

def mpl_axes_quiver(axes, vect, xrange, yrange, **kwargs):
    expr1, expr2 = vect
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func1 = lambdify([x, y], expr1)
    func2 = lambdify([x, y], expr2)
    
    x = np.linspace(xstart, xstop, 10)
    y = np.linspace(ystart, ystop, 10)
    xx, yy = np.meshgrid(x, y)
    u = func1(xx, yy)
    v = func2(xx, yy)
    axes.quiver(xx, yy, u, v, **kwargs)

fig, ax = plt.subplots()
mpl_axes_quiver(ax, [-x / sqrt(x**2 + y**2 + 10), y / sqrt(x**2 + y**2 + 10)], (x, -5, 5), (y, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991891-f11f3b00-7b74-11ea-913a-ee1ea9abf393.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')
y = Symbol('y')

def mpl_axes_streamplot(axes, vect, xrange, yrange, **kwargs):
    expr1, expr2 = vect
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func1 = lambdify([x, y], expr1)
    func2 = lambdify([x, y], expr2)
    
    x = np.linspace(xstart, xstop, 20)
    y = np.linspace(ystart, ystop, 20)
    xx, yy = np.meshgrid(x, y)
    u = func1(xx, yy)
    v = func2(xx, yy)
    axes.streamplot(xx, yy, u, v, **kwargs)

fig, ax = plt.subplots()
mpl_axes_streamplot(ax, [-x / sqrt(x**2 + y**2 + 10), y / sqrt(x**2 + y**2 + 10)], (x, -5, 5), (y, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991917-0ac08280-7b75-11ea-9bc0-d3eda001300f.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')
y = Symbol('y')

def mpl_axes_contour(axes, expr, xrange, yrange, **kwargs):
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func = lambdify([x, y], expr)
    
    x = np.linspace(xstart, xstop, 100)
    y = np.linspace(ystart, ystop, 100)
    xx, yy = np.meshgrid(x, y)
    z = func(xx, yy)
    axes.contour(xx, yy, z, **kwargs)

fig, ax = plt.subplots()
mpl_axes_contour(ax, sin(x**2 + y**2) / (x**2 + y**2), (x, -5, 5), (y, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991928-16ac4480-7b75-11ea-92d6-fc42b74afac4.png)

```
from sympy import *
import matplotlib.pyplot as plt
import numpy as np

x = Symbol('x')
y = Symbol('y')

def mpl_axes_matshow(axes, expr, xrange, yrange, **kwargs):
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func = lambdify([x, y], expr)
    
    x = np.linspace(xstart, xstop, 100)
    y = np.linspace(ystart, ystop, 100)
    xx, yy = np.meshgrid(x, y)
    z = func(xx, yy)
    axes.matshow(z, **kwargs)

fig, ax = plt.subplots()
mpl_axes_matshow(ax, sin(x**2 + y**2) / (x**2 + y**2), (x, -5, 5), (y, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991945-23309d00-7b75-11ea-9d69-7cc199e30195.png)

```
from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
from sympy import *

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = Symbol('x')
y = Symbol('y')

def mpl_axes3d_plot_wireframe(axes, expr, xrange, yrange, **kwargs):
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func = lambdify([x, y], expr)
    
    x = np.linspace(xstart, xstop, 20)
    y = np.linspace(ystart, ystop, 20)
    xx, yy = np.meshgrid(x, y)
    z = func(xx, yy)
    axes.plot_wireframe(xx, yy, z, **kwargs)

mpl_axes3d_plot_wireframe(ax, sin(sqrt(x**2 + y**2)), (x, -5, 5), (y, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991984-3ba0b780-7b75-11ea-84e6-3e9badfc17bd.png)

```
from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
from sympy import *

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = Symbol('x')
y = Symbol('y')

def mpl_axes3d_plot_surface(axes, expr, xrange, yrange, **kwargs):
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func = lambdify([x, y], expr)
    
    x = np.linspace(xstart, xstop, 100)
    y = np.linspace(ystart, ystop, 100)
    xx, yy = np.meshgrid(x, y)
    z = func(xx, yy)
    axes.plot_surface(xx, yy, z, **kwargs)

mpl_axes3d_plot_surface(ax, sin(sqrt(x**2 + y**2)), (x, -5, 5), (y, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78991999-45c2b600-7b75-11ea-99f6-a9e96cbedab9.png)

```
from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
from sympy import *
​
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
​
x = Symbol('x')
y = Symbol('y')
​
def mpl_axes3d_scatter(axes, expr, xrange, yrange, **kwargs):
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    func = lambdify([x, y], expr)
    
    x = np.linspace(xstart, xstop, 20)
    y = np.linspace(ystart, ystop, 20)
    xx, yy = np.meshgrid(x, y)
    z = func(xx, yy)
    axes.scatter(xx, yy, z, **kwargs)
​
mpl_axes3d_scatter(ax, sin(sqrt(x**2 + y**2)), (x, -5, 5), (y, -5, 5))
​
plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78992026-507d4b00-7b75-11ea-97c9-a98149b23333.png)

```
from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
from sympy import *

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = Symbol('x')
y = Symbol('y')

def mpl_axes3d_plot(axes, vect, xrange, **kwargs):
    x, xstart, xstop = xrange
    expr1, expr2 = vect
    func1 = lambdify(x, expr1)
    func2 = lambdify(x, expr2)
    
    x = np.linspace(xstart, xstop, 100)
    y = func1(x)
    z = func2(x)
    axes.plot(x, y, z, **kwargs)

mpl_axes3d_plot(ax, (cos(x), sin(x)), (x, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78992047-5b37e000-7b75-11ea-899f-d51bf13c591d.png)

```
from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
from sympy import *

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = Symbol('x')
y = Symbol('y')
z = Symbol('z')

def mpl_axes3d_quiver(axes, vect, xrange, yrange, zrange, **kwargs):
    x, xstart, xstop = xrange
    y, ystart, ystop = yrange
    z, zstart, zstop = zrange
    
    expr1, expr2, expr3 = vect
    func1 = lambdify([x, y, z], expr1)
    func2 = lambdify([x, y, z], expr2)
    func3 = lambdify([x, y, z], expr3)
    
    x = np.linspace(xstart, xstop, 5)
    y = np.linspace(ystart, ystop, 5)
    z = np.linspace(zstart, zstop, 5)
    xx, yy, zz = np.meshgrid(x, y, z)
    u = func1(xx, yy, zz)
    v = func2(xx, yy, zz)
    w = func3(xx, yy, zz)
    axes.quiver(xx, yy, zz, u, v, w, normalize=True, **kwargs)

mpl_axes3d_quiver(ax, [-y, x, 0], (x, -5, 5), (y, -5, 5), (z, -5, 5))

plt.show()
```
![image](https://user-images.githubusercontent.com/34944973/78992062-61c65780-7b75-11ea-8693-d96867450a1f.png)

