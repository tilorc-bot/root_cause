from sympy import *
import traceback
from sympy.solvers.inequalities import solve_univariate_inequality as sui
def show(n,fn):
 try: print(n,fn())
 except Exception as e: print(n,type(e).__name__,str(e)[:100],traceback.extract_tb(e.__traceback__)[-1])
for kwargs in [{},{'real':True}]:
 x,y=symbols('x y',**kwargs)
 eqs=(-y**2+log(y**2/x)+2,-2*x*y+2*x/y)
 r=nonlinsolve(eqs,(x,y))
 print('22723',kwargs,r,r==FiniteSet((E,-1),(E,1)),[[eq.subs({x:a,y:b}).simplify() for eq in eqs] for a,b in r])
 print('manual',solve(eqs,manual=True))
x,y,z,lamda,mu=symbols('x y z lamda mu')
show(22051,lambda: nonlinsolve([(x*y*(lamda+30000*mu)+6*ln(2*y))/x,lamda*x+30000*mu*x+6*ln(x)/y,x*y-10,30000*x*y-1550],*[x,y,lamda,mu]))
show(22051,lambda:nonlinsolve([y*(exp(x)+1),x+exp(x)],x,y))
show(22051,lambda:nonlinsolve([x*y-1,y*z],x,y,z))
show(10033,lambda:sui(sin(x)>0.709,x))
show(10033,lambda:sui(sin(x)+sin(3*x)+sin(2*x)<0,x))
show(10033,lambda:solveset(sin(x)<=0,x,S.Reals))
print('sui',sui.__doc__.split('Notes')[-1][:400])
for f in [abs(sin(x)),Piecewise((sin(x),sin(x)>=0),(-sin(x),sin(x)<0))]:
 show(21858,lambda:solveset(diff(f),x,S.Reals))
A=MatrixSymbol('A',3,3)
e=trace(Identity(3)-A)**2
for f in [e,e.expand(),trace(A)**2]:show(30527,lambda:f.diff(A))
X=MatrixSymbol('x',Symbol('n',integer=True),1)
f=Function('f')
show(26950,lambda:f(X).diff())
show(26950,lambda:f(X).diff(X))
L=Function('L')
show(28799,lambda:L(A).diff(A))
show(28799,lambda:L.diff(A))
show(21026,lambda:solveset((x-2)**Rational(1,3)+2,x,S.Reals))
for n,eq in [(17594,4**(log(3-2**y)/log(2))+4**y-5),(29315,2**(4-y)+2**y-10)]:
 from sympy.solvers.solveset import solveset_complex
 print(n,eq.expand(),solveset_complex(eq.expand(),y))
