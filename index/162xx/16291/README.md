# 16291: ode: improve recognition of separable equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16291](https://github.com/sympy/sympy/issues/16291) |
| **State** | open |
| **Labels** | `simplify`, `solvers.dsolve` |
| **Opened** | 2019-03-17 |
| **Updated** | 2019-03-19 |

## Body

Given this equation we can get a result:
```python
>> eq = cos(x+f(x))+cos(x-f(x)))
>> dsolve(Eq(f(x).diff(x), eq),f(x))
[Eq(f(x), -I*log(I*(-exp(2*I*exp(I*x)) - exp(2*C1 + 2*I*exp(-I*x)) + 2*exp(C1 + I*exp(I*x) + I*exp(-I*x)))/(exp(2*I*exp(I*x)) - exp(2*C1 + 2*I*exp(-I*x))))), Eq(f(x), -I*log(I*(-exp(2*I*exp(I*x)) - exp(2*C1 + 2*I*exp(-I*x)) - 2*exp(C1 + I*exp(I*x) + I*exp(-I*x)))/(exp(2*I*exp(I*x)) - exp(2*C1 + 2*I*exp(-I*x)))))]
```
If `dsolve` would attempt to simplify `eq` after failing to identify it as separable, then
```
>>> simplify(cos(x+f(x))+cos(x-f(x)))
2*cos(x)*cos(f(x))
>> dsolve(Eq(f(x).diff(x), eq),f(x))
[Eq(f(x), -asin(1/tanh(C1 + 2*sin(x))) + pi), Eq(f(x), asin(1/tanh(C1 + 2*sin(x))))]
```

I wonder if a numerical test of separability would be good to have. Musings inspired by #16279:
```
>>> eq=cos(x-y)+cos(x+y)
>>> eq.subs(x,1).subs(y,2).n()
-0.449690190732306
>>> eq.subs(x,2).subs(y,2).n()
0.346356379136388
>>> eq.subs(x,2).subs(y,3).n()
0.823964491331366
>>> eq.subs(x,1).subs(y,3).n()
-1.06979045741075
>>> .82/-1.06,.346/-0.449
(-0.77358490566, -0.770601336303)

more generally, for g(x,y)=f(x)*h(y):

g(2,3)/g(1,3) = g(2,4)/g(1,4)
f(2)*f(3)/(f(1)*f(3)) = f(2)*f(4)/((f(1)*f(4))
->f(2)/f(1) = f(2)/f(1)

g(2,3)*g(1,4) = g(1,3)*g(2,4)

```
There are some good notes that discuss the process of separating odes [here](https://www.math.utah.edu/~gustafso/2250separableEQ.pdf).
