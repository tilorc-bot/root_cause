# 20872: List of issues with the integrate module identified by the stats module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20872](https://github.com/sympy/sympy/issues/20872) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2021-01-28 |
| **Updated** | 2021-05-12 |

## Body

I will be providing a bit of expansion on [this comment](https://github.com/sympy/sympy/issues/20031#issuecomment-729812197).

There are many common use cases in the stats module that reveal bugs in the integrate module. Particularly when it comes to integrals of piecewise functions and Dirac Delta functions. This issue serves as a complete collection of issues currently identified. Please let me know if any of these have been sorted or if I need to add more to the list.

TL;DR The integrate module needs to be able to solve integrals of piecewise functions and of Dirac Delta functions.

# #17321
```python
from sympy import *
x = Symbol('x')
y = Symbol('y')
z = Symbol('z', real=True)
expr = Integral(DiracDelta(z - y*x), (x, 0, 1))

print(expr.doit())
# let u = z - y*x
# actual: 0
# expected: (Heaviside(z) - Heaviside(-y + z))/y
```
# #19793
Upon further inspection, the stats module should have used the _Law of Iterated Expectation_. However, the integrate module should still be able to handle these integrals to some degree. These issues I think are very difficult to deal with.
```python
from sympy import *

x, g = symbols('x g')
n = 5
m = 3

# integral of a piecewise of a sum with a float
expr = Integral(Piecewise((g * Sum(10 ** (x - m) * n ** (-x) * (9 / 10) ** x * g ** (x - 1) * exp(-g / n) * binomial(m, x) / gamma(x), (x, 0, m)), x <= m), (g * Sum(0, (x, 0, m)), True)), (g, 0, oo))
print(expr.doit())
# actual: Piecewise((13.5, (x >= -oo) & (x <= 3)), (0, True))
# expected: 13.5

# integral of a piecewise of a sum with a rational
expr = Integral(Piecewise((g * Sum(10 ** (x - m) * n ** (-x) * (S(9) / 10) ** x * g ** (x - 1) * exp(-g / n) * binomial(m, x) / gamma(x), (x, 0, m)), x <= m), (g * Sum(0, (x, 0, m)), True)), (g, 0, oo))
print(expr.doit())
# actual: Piecewise((27/2, (x >= -oo) & (x <= 3)), (0, True))
# expected: 27/2

# integral of a sum (manually simplified from above)
expr = Integral((g * Sum(10 ** (x - m) * n ** (-x) * (S(9) / 10) ** x * g ** (x - 1) * exp(-g / n) * binomial(m, x) / gamma(x), (x, 0, m))), (g, 0, oo))
print(expr.doit())
# all good

n = 255
m = 100

# integral of a piecewise of a large sum with a float
expr = Integral(Piecewise((g * Sum(10 ** (x - m) * n ** (-x) * (9 / 10) ** x * g ** (x - 1) * exp(-g / n) * binomial(m, x) / gamma(x), (x, 0, m)), x <= m), (g * Sum(0, (x, 0, m)), True)), (g, 0, oo))
print(expr.doit())
# actual: TypeError: bad operand type for abs(): 'FracElement'
# expected: (9/10)*n*m
expr = Integral(Piecewise((g * Sum(10 ** (x - m) * n ** (-x) * (S(9) / 10) ** x * g ** (x - 1) * exp(-g / n) * binomial(m, x) / gamma(x), (x, 0, m)), x <= m), (g * Sum(0, (x, 0, m)), True)), (g, 0, oo))
print(expr.doit())
# actual: RecursionError: maximum recursion depth exceeded while calling a Python object
# expected: (9/10)*n*m

n, m = symbols('n m', integer=True, positive=True)

# integral of a symbolic sum
expr = Integral((g * Sum(10 ** (x - m) * n ** (-x) * (S(9) / 10) ** x * g ** (x - 1) * exp(-g / n) * binomial(m, x) / gamma(x), (x, 0, m))), (g, 0, oo))
print(expr.doit())
# actual: 9*10**(-m)*m*Integral(g*exp(-g/n)*hyper((1 - m,), (2,), -9*g/n), (g, 0, oo))/n
# expected: (9/10)*n*m
```

# #19941
Same as #17321

# #20031
```python
from sympy import *

A, B = symbols('A B', positive=True, integer=True)
expr = Sum(3*4**(1 - B)*Sum(3*4**(1 - A)*KroneckerDelta(0, A + B - 2)/4, (A, 1, oo))/4, (B, 1, oo))
print(expr.doit())
# actual: 0
# expected: 9/16
```

# #20219
Similar to #17321.
```python
from sympy import *

x, y, z = symbols('x y z')
expr = Integral(Piecewise((100*DiracDelta(-z + x/y), (x >= S(1)/50) & (x <= S(3)/100)), (0, True)), (x, S(1)/50, S(3)/100))
print(expr.doit())
# let u = -z + x/y
# simplify a bit
# actual: 0
# expected: Piecewise((-100*y*Heaviside(-z + 1/(50*y)) + 100*y*Heaviside(-z + 3/(100*y)), y > 0), (0, True))
```

# #20535
More of a Sets problem. For `a > 0`, `Intersection(Interval(0, oo), Interval(a, oo))` should be able to simplify but does not. #20650 will try to fix this. I'm not sure if it has stalled or not.
```python
from sympy import *

x = symbols('x')
a = symbols('a', positive=True)
expr = Integral(exp(-x), (x, Intersection(Interval(0, oo), Interval(a, oo))))
print(expr.doit())
# actual: AttributeError: 'Intersection' object has no attribute 'as_coeff_Mul'
# expected: exp(-a)
```

# #20755
#20770 is working on this. I'm not sure if it has stalled or not.
```python
from sympy import *

x = symbols('x')
expr = Integral(Piecewise((Abs(tan(x)), (x >= -1) & (x <= 1)), (0, True)), (x, -1, 1))
print(expr.doit())
# actual: TypeError: Invalid comparison of non-real zoo
# expected: -2*log(cos(1))
```

Please let me know if any of these have been sorted or if I need to add more to the list.
