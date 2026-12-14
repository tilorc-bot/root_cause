# 14448: Singular behavior of integration with symbols created with sympy.matrices.expressions.matexpr.MatrixSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14448](https://github.com/sympy/sympy/issues/14448) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-03-09 |
| **Updated** | 2018-03-11 |

## Body

I came across what I believe is a wrong behavior while integrating expression with symbols created by MatrixSymbol.

My program is the following

```
from sympy import *
def MyMatrixSymbol(name,shape=(2,2)):
    X = []
    for i in range(shape[0]):
        row = []
        for j in range(shape[1]):
            row.append(Symbol(name+'['+str(i)+','+str(j)+']'))
        X.append(row)
    return Matrix(X)

print 'Declaring symbols manually'
x = Symbol('x')
y = Symbol('y')
z = Symbol('z')
exp = (-x - z + 1)/(z - 1)
exp = integrate(exp, (x, 0, 1-z))
exp = integrate(exp, (y, 0, 1-z))
exp = integrate(exp, (z, 0, 1))
print 'res= ', simplify(exp)
print ' '


print 'Declaring symbols manually in a list'
xi=list()
xi.append(Symbol('x'))
xi.append(Symbol('y'))
xi.append(Symbol('z'))
exp = (-xi[0] - xi[2] + 1)/(xi[2] - 1)
exp = integrate(exp, (xi[0], 0, 1-xi[2]))
exp = integrate(exp, (xi[1], 0, 1-xi[2]))
exp = integrate(exp, (xi[2], 0, 1))
print 'res= ', simplify(exp)
print ' '

print 'Declaring symbols with MatrixSymbols and []'
xi = MatrixSymbol('xi', 3, 1)
exp = (-xi[0] - xi[2] + 1)/(xi[2] - 1)
exp = integrate(exp, (xi[0], 0, 1-xi[2]))
exp = integrate(exp, (xi[1], 0, 1-xi[2]))
exp = integrate(exp, (xi[2], 0, 1))
print 'res= ', simplify(exp)
print ' '

print 'Declaring symbols with MatrixSymbols and [,]'
xi = MatrixSymbol('xi', 3, 1)
exp = (-xi[0,0] - xi[2,0] + 1)/(xi[2,0] - 1)
exp = integrate(exp, (xi[0,0], 0, 1-xi[2,0]))
exp = integrate(exp, (xi[1,0], 0, 1-xi[2,0]))
exp = integrate(exp, (xi[2,0], 0, 1))
print 'res= ', simplify(exp)
print ' '

print 'Declaring symbols with MatrixSymbols and [] + intensive use of simplify'
xi = MatrixSymbol('xi', 3, 1)
exp = (-xi[0] - xi[2] + 1)/(xi[2] - 1)
exp = simplify(integrate(exp, (xi[0], 0, 1-xi[2])))
exp = simplify(integrate(exp, (xi[1], 0, 1-xi[2])))
exp = simplify(integrate(exp, (xi[2], 0, 1)))
print 'res= ', simplify(exp)
print ' '

print 'Declaring symbols with MyMatrixSymbols'
xi = MyMatrixSymbol('xi', (3, 1))
exp = (-xi[0] - xi[2] + 1)/(xi[2] - 1)
exp = integrate(exp, (xi[0], 0, 1-xi[2]))
exp = integrate(exp, (xi[1], 0, 1-xi[2]))
exp = integrate(exp, (xi[2], 0, 1))
print 'res= ', simplify(exp)
print ' '
```
The output is:
Declaring symbols manually
res=  -1/6
 
Declaring symbols manually in a list
res=  -1/6
 
Declaring symbols with MatrixSymbols and []
res=  -(xi[2, 0] - 1)**2*Integral(1, (xi[2, 0], 0, 1))/2
 
Declaring symbols with MatrixSymbols and [,]
res=  -(xi[2, 0] - 1)**2*Integral(1, (xi[2, 0], 0, 1))/2
 
Declaring symbols with MatrixSymbols and [] + intensive use of simplify
res=  -1/6
 
Declaring symbols with MyMatrixSymbols
res=  -1/6

As you can see the items :
Declaring symbols with MatrixSymbols and [] 
Declaring symbols with MatrixSymbols and [,]
give an odd result : there should not be anymore dependence to "xi[2, 0]"

I tried a very simple function of what I thought MatrixSymbols  was doing (see def MyMatrixSymbol)
and the output is allright.

Am I missing somethig ?
