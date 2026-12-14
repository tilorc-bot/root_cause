# 4315: series expansion of piecewise fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4315](https://github.com/sympy/sympy/issues/4315) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2008-11-24 |
| **Updated** | 2021-11-19 |

## Body

bc.. In [1]: Piecewise?

In [2]: %doctest_mode
**\* Pasting of code with ">>>" or "..." has been enabled.
Exception reporting mode: Plain
Doctest mode is: ON

> > > ```
> > >   >>> f = x**2
> > > 
> > >   >>> g = log(x)
> > > 
> > >   >>> p = Piecewise( (0, x<-1), (f, x<=1), (g, True))
> > > ```
> > > 
> > > %doctest_mode
> > > Exception reporting mode: Verbose
> > > Doctest mode is: OFF

In [7]: p
Out[7]: 
⎧  0     for x < -1
⎪  
⎪   2  
⎨  x     for x ≤ 1 
⎪  
⎪log(x)  otherwise 
⎩                  

In [8]: p.series(x, 0, 5)
ERROR: An unexpected error occurred while tokenizing input
The following traceback may be corrupted or invalid
The error message is: ('EOF in multi-line statement', (21, 0))

---

AssertionError                            Traceback (most recent call last)

/home/ondra/repos/sympy/<ipython console> in <module>()

/home/ondra/repos/sympy/sympy/core/basic.pyc in series(self=Piecewise((0, x
< -1), (x**2, x <= 1), (log(x), 1)), x=x, point=0, n=5, dir='+')
   2027         point = sympify(point)
   2028         if dir == "+":
-> 2029             return self.nseries(x, point, n)
   2030         elif dir == "-":
   2031             return self.subs(x, -x).nseries(x, -point, n).subs(x, -x)

/home/ondra/repos/sympy/sympy/core/basic.pyc in nseries(self=Piecewise((0,
x < -1), (x**2, x <= 1), (log(x), 1)), x=x, x0=0, n=5)
   2094         See also lseries().
   2095         """
-> 2096         return self._eval_nseries(x, x0, n)
   2097 
   2098     def _eval_nseries(self, x, x0, n):

/home/ondra/repos/sympy/sympy/core/function.pyc in
_eval_nseries(self=Piecewise((0, x < -1), (x**2, x <= 1), (log(x), 1)),
x=x, x0=0, n=5)
    282 
    283     def _eval_nseries(self, x, x0, n):
--> 284         assert len(self.args) == 1
        i = undefined
        global S = S
        global N = undefined
        global R = undefined
        global s.home = undefined
        global ondra = undefined
        global repos = undefined
        global sympy = undefined
        global core = undefined
        global function.pyt = undefined
        global __call__ = undefined
        global s = undefined
        global c = undefined
        global C = <sympy.core.basic.ClassesRegistry instance at 0x89d7ccc>
        global t = undefined
        global o = undefined
        global j = undefined
        global p = undefined
        global Sn = undefined
        global xC = undefined
        global D = undefined
        global q = undefined
        global W = undefined
        global Sq = undefined
        n = 5
        global R2 = undefined
        global R7 = undefined
        global Rj = undefined
        global Rx = undefined
        global Rk = undefined
        global selfexprt = undefined
        global otherexprt = undefined
        global selfargt = undefined
        global otherarg = undefined
        global **eq** = undefined
        global R8 = undefined
        global function.pyR = undefined
        global h = undefined
        global d = undefined
        global Differentiate = undefined
        global f = undefined
        global respect = undefined
        global to = undefined
        x = x
        global It = undefined
        global just = undefined
        global a = undefined
        global wrapper = undefined
        global unify.diff = undefined
        global the = undefined
        global Derivative = <class 'sympy.core.function.Derivative'>
        global it = undefined
        global interface = undefined
        global similar = undefined
        global that = undefined
        global of = undefined
        global integrate = undefined
        global see = undefined
        global http = undefined
        global documents.wolfram.com = undefined
        global v5 = undefined
        global Built = undefined
        global inFunctions = undefined
        global AlgebraicComputation = undefined
        global Calculus = undefined
        global D.html = undefined
        global R1 = undefined
        global fR = undefined
        global timesR1 = undefined
        global function.pyR_ = undefined
        global K = undefined
        global Expand = undefined
        global an = undefined
        global expression = undefined
        global using = undefined
        global hints.This = undefined
        global around = undefined
        global Basic.expand = <unbound method Basic.expand>
        global docstring = undefined
        global thourough = undefined
        global this = undefined
        global function.In = undefined
        global isympy = undefined
        global you = undefined
        global can = undefined
        global type = undefined
        global enter.R = undefined
        global Rw = undefined
        global function.pyRw = undefined
        global basicR = undefined
        global operationsR = undefined
        global cacheR = undefined
        global itertoolsR = undefined
        global numbersR = undefined
        global symbolR = undefined
        global addR = undefined
        global multidimensionalR = undefined
        global Rv = undefined
        global R4 = undefined
        global R_ = undefined
        global _t = undefined
        global mul = undefined
        global function.pys = undefined
        global module = undefined
        global sT = undefined
        global y = undefined
    285         arg = self.args[0]
    286         arg0 = arg.limit(x, 0)

AssertionError: 

In [9]:

p. Original issue for "#4315":https://github.com/sympy/sympy/issues/4315: "http://code.google.com/p/sympy/issues/detail?id=1216":http://code.google.com/p/sympy/issues/detail?id=1216

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

