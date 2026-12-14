# 18028: Designing a new function framework

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18028](https://github.com/sympy/sympy/issues/18028) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-12-09 |
| **Updated** | 2020-07-11 |

## Body

There had been some discussions of redesigning the sympy functions as a first class basic instance, rather than a class.
https://groups.google.com/forum/#!topic/sympy/Jjdd0ptqvYc
https://github.com/sympy/sympy/pull/13872

The problems that the old design isn't capable of are:
1. Defining function compositions, differential operators without using some dummy symbols, like 
![image](https://user-images.githubusercontent.com/34944973/70436921-bf666c80-1acd-11ea-9644-6eddf494c3af.png), ![image](https://user-images.githubusercontent.com/34944973/70436825-84643900-1acd-11ea-98c5-da10ded6bc8d.png), ...

2. Defining parametrized functions, like defining a linear operator using explicit matrices, or creating a discrete function using permutations.

3. `sin`, `cos` are not displayed in LaTeX form in the Jupyter with the old framework, but if they are made basic instances, it can be possible to print them directly.

4. Implementing same function over different domains, like a `log` defined only for positive real numbers, or such. However, every functions had to be defined all over the complex domains in the old framework.

5. Mathematica has an implementation like
https://reference.wolfram.com/language/ref/FunctionDomain.html

I would propose an idea to design a new `Function` and `FunctionApplication` framework like below
The differences would be:
1. `eval` would be in instance method instead of the class method, such that it can be aware of the domain, codomain, or any parameters that can define a function.
2. The new function construct can be traversed and some computation can be done.
3. `sin(x)` would not be an instance of `sin`.

```python
from .basic import Basic
from .singleton import S
from .sympify import _sympify
from .evaluate import global_evaluate
from .expr import Expr


class NewFunction(Basic):
    def __new__(cls,
        *args, domain=S.UniversalSet, codomain=S.UniversalSet):
        domain = _sympify(domain)
        codomain = _sympify(codomain)
        args = [_sympify(arg) for arg in args]
        return Basic.__new__(cls, *args, domain, codomain)

    @property
    def domain(self):
        return self.args[-2]

    @property
    def codomain(self):
        return self.args[-1]

    def eval(self, *args):
        return None

    def __call__(self, *args, evaluate=global_evaluate[0]):
        if evaluate:
            ret = self.eval(*args)
            if ret is not None:
                return ret
        return AppliedFunction(self, *args, evaluate=False)


class AppliedFunction(Expr):
    def __new__(cls, func, *args, evaluate=global_evaluate[0]):
        if evaluate:
            return func.__call__(*args)
        return Expr.__new__(cls, func, *args)
```

And some examples are:
```
from sympy import *
from sympy.combinatorics import *

x = Symbol('x', real=True)
y = Symbol('y', real=True)

# Defining a simple function that multiplies 2
class MultiplyTwo(NewFunction):
    def __new__(cls):
        return NewFunction.__new__(cls, domain=S.Reals, codomain=S.Reals)
    
    def eval(self, arg):
        arg = sympify(arg)
        if arg in self.domain:
            return arg * 2
        
multiply_two = MultiplyTwo()

display(multiply_two)
display(multiply_two(2))
display(multiply_two(x))
display(multiply_two(x).subs(x, 4))
display(multiply_two(multiply_two(x)))
```

Defining exponential over different domains:
```
# Defining an exponential over only a real domain
class Exp(NewFunction):
    def __new__(cls):
        return NewFunction.__new__(cls, domain=S.Reals, codomain=S.Reals)
    
    def eval(self, arg):
        from sympy.functions import exp
        arg = sympify(arg)
        if arg in self.domain:
            return sin.eval(arg)
    
exp = Exp()
display(exp)
display(exp(0))
display(exp(I))

# Defining an exponential over complex domain
class Exp(NewFunction):
    def __new__(cls):
        return NewFunction.__new__(cls, domain=S.Complexes, codomain=S.Complexes)
    
    def eval(self, arg):
        from sympy.functions import exp
        arg = sympify(arg)
        if arg in self.domain:
            return sin.eval(arg)
        
exp = Exp()
display(exp)
display(exp(0))
display(exp(I))
display(exp(x))
```

Defining linear transformation operators
```
# Defining a parametrized linear transformation function
class LinearTransform(NewFunction):
    def __new__(cls, mat):
        return NewFunction.__new__(cls, mat, domain=S.Reals*S.Reals, codomain=S.Reals*S.Reals)
    
    def eval(self, *args):
        arg = Tuple(*args)
        if arg in self.domain:
            return self.args[0] * Matrix(args)
        
t = LinearTransform(Matrix([[1, 2], [3, 4]]))
display(t)
display(t(1, 2))
display(t(x, y))
```

Defining composite linear transformation function
```
# Example of creating a composition
class LinearTransformComposition(NewFunction):
    def __new__(cls, f1, f2):
        m1 = f1.args[0]
        m2 = f2.args[0]
        m = m1 * m2
        return LinearTransform(m)

t1 = LinearTransform(Matrix([[1, 2], [3, 4]]))
t2 = LinearTransform(Matrix([[1, 0], [0, -1]]))
t = LinearTransformComposition(t1, t2)
display(t)
display(t(1, 2))
display(t(x, y))
```
