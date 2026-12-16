from sympy import *
from sympy.integrals import meijerint as mi
import sys
print(sys.argv[1],mi.__file__)
x,a=symbols('x a')
if sys.argv[1]=='probe':
 import importlib
 from sympy.functions.elementary.complexes import unpolarify
 mi=importlib.import_module('sympy.simplify.powsimp')
 orig=mi.powdenest
 def probe(f,*args,**kw):
  if sys._getframe(1).f_code.co_name=='_meijerint_indefinite_1' and kw.get('polar'):
   print('skip polar step')
   return unpolarify(f)
  return orig(f,*args,**kw)
 mi.powdenest=probe
if sys.argv[1]=='gradient':
 for X in [MatrixSymbol('x',Symbol('n',integer=True),1),MatrixSymbol('X',3,3)]:
  f=Function('f')(X)
  print('gradient',X,f.diff(X),f.diff())
 sys.exit()
for n,f,at,opts in [(23566,1/sqrt(x**2-1),-2,dict(meijerg=True)),(30234,1/(1+sqrt(1-x**2)),-2+I/10,dict(meijerg=True)),(30231,sqrt(x**2-9)/x,-4,{}),(30236,x**2/sqrt(a**2-x**2),-3,{}),(30319,1/(x*sqrt(x**2-2)),-S(333)/64,{}),(18060,1/(x*sqrt(x**2-1)),-2,{})]:
 F=integrate(f,x,**opts)
 print(n,at,(f-F.diff(x)).subs({x:at,a:2}).n(9),str(F)[:125])
