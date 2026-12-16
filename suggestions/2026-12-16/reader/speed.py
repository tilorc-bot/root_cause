import signal,time,sys,traceback
from sympy import *
x=Symbol('x')
def stop(sig,f):
 print('stack',[(s.name,s.lineno) for s in traceback.extract_stack(f) if 'rootisolation' in s.filename or 'rootoftools' in s.filename])
 raise TimeoutError
signal.signal(signal.SIGALRM,stop)
def timed(n,fn):
 t=time.monotonic()
 signal.alarm(7)
 try: print(n,fn())
 except TimeoutError:print(n,'timeout')
 finally:
  signal.alarm(0)
  print('seconds',time.monotonic()-t)
r=CRootOf(x**12-3*x**10+9*x**8-4*x**6+9*x**4-3*x**2+1,11)
timed(28486,lambda:r.evalf())
timed(28486,lambda:r.evalf(100))
roots=[CRootOf(x**5+11*x-2,i) for i in range(5)]
sol=sum(c*exp(r) for r in roots for c in [-2,11*r,r**5])
print(len(sol.args))
timed(15743,lambda:sol.evalf())
