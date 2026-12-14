# 4446: creating lambda evaluator failed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4446](https://github.com/sympy/sympy/issues/4446) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting` |
| **Opened** | 2009-03-25 |
| **Updated** | 2021-11-19 |

## Body

bc.. V 6.5
the following code Crash:
- cannot do a correct loop to display 1000 circle : why catch an exception ?
  -the labels of the second plot "p2" are not correcly displayed 

Warning: creating lambda evaluator failed. Falling back on sympy subs
evaluator.
Warning: creating lambda evaluator failed. Falling back on sympy subs
evaluator.
Uncaught exception in event loop: valeur non valide

from sympy.geometry.point import Point
from sympy.geometry.ellipse import Circle
from sympy import *

p = Plot(axes='label_axes=True', visible=False)

for i in range (10):
  try:
      c=  Circle(Point(0,0), i)
      p[i] = c
  except Exception, err:
      print str(err)

p.show()

p2 = Plot(axes='label_axes=True')

c = Circle(Point(0,0), 1)
t = c.tangent_line(c.random_point())
p2[0] = c
p2[1] = t

p. Original issue for "#4446":https://github.com/sympy/sympy/issues/4446: "http://code.google.com/p/sympy/issues/detail?id=1347":http://code.google.com/p/sympy/issues/detail?id=1347

p. Original author: "https://code.google.com/u/102679851029648305776/":https://code.google.com/u/102679851029648305776/

