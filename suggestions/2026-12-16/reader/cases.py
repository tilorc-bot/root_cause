from sympy import *
import sys,sympy
print(sympy.__file__)
x,y=symbols('x y')
t=Symbol('t',real=True)
mode=sys.argv[1]
if mode=='trig':
 print('15402',Integral(abs(sin(x)),(x,0,7*pi)).doit())
 print('18384',Integral(abs(sin(t)*cos(t)),(t,pi,2*pi)).doit())
 print('23223',Integral(abs(cos(t)),(t,-pi/2,pi/2)).doit(),Integral(abs(sin(t)*cos(t)),(t,0,2*pi)).doit(),[integrate(abs(sin(t)),(t,0,j*pi)) for j in (3,4)])
 r=Piecewise((-cos(x), (x > -pi)&(x < -pi/2)),(cos(x), (x > -pi/2)&(x<pi/2)),(-cos(x),(x>pi/2)&(x<pi)))
 print('21387',integrate(abs(cos(x))*sin(x),(x,-pi,pi)),integrate(r*sin(x),(x,-pi,pi)))
 print('25052/27379',*[integrate(f,(x,-pi/2,0)) for f in (Abs(cos(x)),sqrt(cos(x)**2))])
 print('28400',*[integrate(f,(x,0,2*pi)) for f in (abs(sin(2*x)),abs(cos(2*x)),abs(sin(3*x)))])
 for n,f,p in [(10140,cos(x)<0,-pi),(13290,cos(x)<S.Half,-pi),(18346,Gt(sin(x),0),5*pi/2),(27573,sin(x)>0,5*pi/2),(19997,sin(x)<cos(x),2*pi)]:
  s=solveset(f,domain=S.Reals) if n==10140 else solveset(f,x,S.Reals)
  print(n,s,p,f.subs(x,p),s.contains(p))
if mode=='matrix':
 n=Symbol('n',positive=True,integer=True)
 X,Y=[MatrixSymbol(i,n,1) for i in 'XY']
 print('26288',X.diff(Y),(X+Y).diff(Y))
 X=MatrixSymbol('X',3,3)
 a=MatrixSymbol('a',3,1)
 for z in [sqrt(a.T*a),a.T*a]:
  print('28617',z.diff(X),z[0,0].diff(X))
 for k,l in [('A','M'),('Y','X')]:
  A=MatrixSymbol(k,2,3)
  M=MatrixSymbol(l,2,2)
  print('31748/30900',A.T*M*A,ask(Q.positive_definite(A.T*M*A),Q.positive_definite(M)&Q.fullrank(A)),ask(Q.positive_definite(A.T*A),Q.fullrank(A)))
 for b in [AccumBounds(-1,1),limit(sin(1/x),x,0)]:
  print('31708/30844',srepr(b),S(srepr(b))==b,S(str(b))==b)
  try:print(eval(srepr(b))==b)
  except NameError as e:print(e)
if mode=='nonlin':
 m,n=symbols('m n',real=True)
 print('17594',nonlinsolve([2**x+2**y-3,4**x+4**y-5],[x,y]))
 print('29315',nonlinsolve([x+y-4,2**x+2**y-10],x,y))
 print('30849',nonlinsolve([2**m-2**(2*n),4*2**m-2**(4*n)],m,n))
if mode in ('beta','originalbeta'):
 a,b=symbols('a b',positive=True)
 extra=[t**(a-1)*(1-t)**(b-1),t**(a+0.5-1)*(1-t)**(b-1)] if mode=="originalbeta" else []
 for e in extra+[t**(a-0.5)*sqrt(1-t)]:
  print('26477',Integral(e,(t,0,1)).doit().simplify())
 for p,q in [(S(1)/3,S.Half),(-S(3)/4,-S.Half)]:
  print('29751',integrate(x**p*(1-x)**q,(x,0,1)).n(),beta(p+1,q+1).n())
 for v in ([t,a] if mode=="originalbeta" else [t]):
  g=sqrt(v)*sqrt(1-v)
  print('31365',*[integrate(f*g,(v,0,1)) for f in [(v-1)**2,v*(1-v)*diff((1-v)**2,v)**2,4*v*(1-v)**3]])
 print('29792',integrate(sqrt(2-x)*sqrt(1/(2-x)),(x,0,1)))
if mode=='root':
 a=Symbol('a',positive=True)
 print('18060',integrate(1/x/sqrt(x*x-1),(x,-oo,-2)))
 for f,p in [(1/x/sqrt(x*x-1),-2),(1/(x*sqrt(x**2-a**2)),-3),(sqrt(x**2-9)/x,-4),(1/(x*sqrt(x**2-2)),-2),(x**2/sqrt(y**2-x**2),-3)]:
  F=integrate(f,x)
  print(f,F,(f-diff(F,x)).subs({a:2,y:2,x:p}).n())
if mode=='poly':
 u=Symbol('x',positive=True)
 for v,k,l,h in [(u,1,0,1),(x,2,1,3),(x,1,0,1),(x,3,1,3)]:
  f=log(v)/(v+k)
  print(v,k,integrate(f,v),(diff(integrate(f,v),v)-f).subs(v,2).n(),integrate(f,(v,l,h)).n())
if mode=='logs':
 for v,f in [(x,log(x)+log(x-1)-log(2)),(t,2*log(t)-log(t**2)),(t,log(t-3)+log(t+3))]:
  print(f,solveset(f,v,S.Reals),simplify(f.subs(v,-sqrt(10) if f.has(t-3) else -1)))
if mode=='more':
 from itertools import islice
 u=Union(Range(0,5),Range(3,8))
 print('31145',list(u),sum(u),sum(set(u)),list(islice(Union(Range(0,oo,2),Range(0,oo,3)),8)))
 b=AccumBounds(-1,2)**-2
 print('31129',b,0 in b,S(1)/10 in b,limit(sin(1/x)**-2,x,0))
 print('29567',limit(sin(t+1/t)-sin(t),t,oo))
 z=integrate(1/(x*sqrt(1-log(x)**2)),(x,1,E))
 print('31029',z,z.evalf(16),integrate(1/sqrt(1-x**2),(x,0,1)))
 h=2**((x*(y+1)+1)**2)
 print('31783',expand(h),expand(expand(h)))
 print('30114',[solveset(Eq(g(x),c),x,domain=S.Reals) for g,c in [(asin,2),(asin,-2),(acos,4),(acos,-1),(atan,2),(acot,4),(asec,4),(acsc,2),(acosh,-1),(asech,-1)]])
 print('13290',((x>0)|Eq(cos(x),0)).as_set())
if mode=='phase':
 v=Symbol('v',real=True)
 n=Symbol('n')
 print('27234',Intersection(Interval(0,2*pi),ImageSet(Lambda(n,2*n*pi-t),Integers)))
 r=Integral(Abs(cos(t+v)),v).doit()
 print('27234',r,simplify(r.diff(v)-abs(cos(t+v))))
if mode=='frac':
 d=Matrix([cos(x),sin(x)]).diff(x)
 v=simplify(sqrt(Abs(d[0]**2-d[1]**2)))
 z=integrate(v,(x,0,2*pi))
 print('26068',v,z)
 print(z.evalf(3),8*integrate(v,(x,0,pi/4)).evalf(3))
if mode=='root2':
 f=sqrt(x**2-1)/x
 F=integrate(f,x)
 print('30319 item5',F,(f-F.diff(x)).subs(x,-2).n())
if mode=='heavy':
 print('29792',integrate(sqrt(2-x)*sqrt(1/(2-x)),(x,0,1)))
 print('26071',integrate((0.5-x)*Heaviside(x-0.5),(x,0,0.5)))
 for mu in [y,Symbol('mu',positive=True)]:
  f=Heaviside(x-mu)
  for v in [f,f*f]:print('24274',v,integrate(integrate(v,(x,0,1)),(mu,0,1)).evalf())
 r,s=symbols('r s',real=True)
 for a in [t,Symbol('a',positive=True)]:
  v=integrate(Heaviside(r-s)*exp(s-r),(s,-a,0))
  print('21559',v,v.subs(a,1).subs(r,-S.Half).n())
