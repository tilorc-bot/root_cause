# 4297: pickle does not work for Function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4297](https://github.com/sympy/sympy/issues/4297) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2008-11-16 |
| **Updated** | 2024-04-09 |

## Body

bc.. Following code -

import pickle
from sympy import *
v = (x,y,z) = symbols('x','y','z')
f = Function('f')(*v)
print f
print pickle.dumps(f)

Produces output -

f(x, y, z)
Traceback (most recent call last):
  File "pickletest.py", line 14, in <module>
    print pickle.dumps(f)
  File "/usr/lib/python2.5/pickle.py", line 1366, in dumps
    Pickler(file, protocol).dump(obj)
  File "/usr/lib/python2.5/pickle.py", line 224, in dump
    self.save(obj)
  File "/usr/lib/python2.5/pickle.py", line 331, in save
    self.save_reduce(obj=obj, *rv)
  File "/usr/lib/python2.5/pickle.py", line 401, in save_reduce
    save(args)
  File "/usr/lib/python2.5/pickle.py", line 286, in save
    f(self, obj) # Call unbound method with explicit self
  File "/usr/lib/python2.5/pickle.py", line 562, in save_tuple
    save(element)
  File "/usr/lib/python2.5/pickle.py", line 295, in save
    self.save_global(obj)
  File "/usr/lib/python2.5/pickle.py", line 748, in save_global
    (obj, module, name))
pickle.PicklingError: Can't pickle f: it's not found as sympy.core.function.f

pickle not working for Function!

p. Original issue for "#4297":https://github.com/sympy/sympy/issues/4297: "http://code.google.com/p/sympy/issues/detail?id=1198":http://code.google.com/p/sympy/issues/detail?id=1198

p. Original author: "https://code.google.com/u/100789173971217230647/":https://code.google.com/u/100789173971217230647/

