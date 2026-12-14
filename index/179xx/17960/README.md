# 17960: nonlinsolve takes too long

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17960](https://github.com/sympy/sympy/issues/17960) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-11-25 |
| **Updated** | 2019-11-27 |

## Body

Is it fine that sympy solves this more than 10 minutes?

```
from sympy import *
from sympy.solvers.solveset import nonlinsolve
x, y, a, b, c, l = symbols('x y a b c l')
#k, m, n = symbols('k m n', integer=True)
#f, g, h = symbols('f g h', cls=Function)
R=Rational
f=(sqrt(R(3))*b/(sqrt(R(2))*c)+R(1))*\
   (sqrt(R(2))*a/(R(3)*b)+R(1))**R(2)*(c/(R(7)*sqrt(R(3))*a)+R(1))**R(4)
L=c-(sqrt(R(1)-a**R(2))*b+sqrt(R(1)-b**R(2))*a)
g=f+l*L
d=[diff(g,i) for i in [a,b,c,l]]
z=nonlinsolve(d,a,b,c,l)

$ python3.8 -m pip show sympy
Name: sympy
Version: 1.4
Summary: Computer algebra system (CAS) in Python
Home-page: https://sympy.org
Author: SymPy development team
Author-email: sympy@googlegroups.com
License: BSD
Location: /usr/local/lib/python3.8/site-packages
Requires: mpmath
Required-by: 
$ uname -a
Linux topagent8-Lenovo-ideapad-100-15IBD 4.15.0-70-generic #79-Ubuntu SMP Tue Nov 12 10:36:11 UTC 2019 x86_64 x86_64 x86_64 GNU/Linux
$ lsb_release -a
No LSB modules are available.
Distributor ID:	Ubuntu
Description:	Ubuntu 18.04.3 LTS
Release:	18.04
Codename:	bionic
$ python3.8 --version
Python 3.8.0
$ ps -ef | grep python3.8
*** 15347  2707  0 00:30 tty1     00:00:30 /usr/local/bin/python3.8 /usr/bin/idle-python3.8
*** 16534 15347 99 01:11 tty1     00:31:40 /usr/local/bin/python3.8 -c __import__('idlelib.run').run.main(True) 36411
*** 20763 19617  0 01:43 pts/2    00:00:00 grep --color=auto python3.8
