# 4269: ordering of classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4269](https://github.com/sympy/sympy/issues/4269) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2008-10-20 |
| **Updated** | 2021-11-19 |

## Body

bc.. Here is the main problem isolated:

ondra@fuji:~/repos/sympy$ python2.6 r.py 
e1: [x**3, 1, x**4, x, x**2]
e2: [1, x, x**2, x**3, x**4]
set(e1): set([1, x, x**2, x**4, x**3])
set(e2): set([1, x, x**2, x**4, x**3])
spr(set(e1): set([x**2, x**3, x**4, 1, x])
spr(set(e2): set([x**2, x**3, x**4, 1, x])
ondra@fuji:~/repos/sympy$ vim r.py 
ondra@fuji:~/repos/sympy$ vim r.py 
ondra@fuji:~/repos/sympy$ cat r.py 
from sympy import *
from sympy.core.basic import StrPrinter

var("x")

spr = StrPrinter.doprint

e1 = [x**3, 1, x**4, x, x**2]
e2 = [1, x, x**2, x**3, x**4]

print "e1:", e1
print "e2:", e2
print "set(e1):", set(e1)
print "set(e2):", set(e2)
print "spr(set(e1)):", spr(set(e1))
print "spr(set(e2)):", spr(set(e2))
ondra@fuji:~/repos/sympy$ python2.5 r.py 
e1: [x**3, 1, x**4, x, x**2]
e2: [1, x, x**2, x**3, x**4]
set(e1): set([1, x, x**2, x**4, x**3])
set(e2): set([1, x, x**2, x**4, x**3])
spr(set(e1)): set([1, x, x**2, x**3, x**4])
spr(set(e2)): set([1, x, x**2, x**3, x**4])
ondra@fuji:~/repos/sympy$ python2.6 r.py 
e1: [x**3, 1, x**4, x, x**2]
e2: [1, x, x**2, x**3, x**4]
set(e1): set([1, x, x**2, x**4, x**3])
set(e2): set([1, x, x**2, x**4, x**3])
spr(set(e1)): set([x**2, x**3, x**4, 1, x])
spr(set(e2)): set([x**2, x**3, x**4, 1, x])

Notice the lines with spr(set(e1)). They are sorted in python2.5 (and also
in 2.4, not shown here), but unsorted in python2.6.

p. Original issue for "#4269":https://github.com/sympy/sympy/issues/4269: "http://code.google.com/p/sympy/issues/detail?id=1170":http://code.google.com/p/sympy/issues/detail?id=1170

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

p. Original owner: "https://code.google.com/u/101069955704897915480/":https://code.google.com/u/101069955704897915480/

