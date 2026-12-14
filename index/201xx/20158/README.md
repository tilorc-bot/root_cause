# 20158: Add a klass attribute to Basic to partition sympy objects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20158](https://github.com/sympy/sympy/issues/20158) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-09-27 |
| **Updated** | 2020-12-01 |

## Body

I've been thinking for some time that we need a better way to distinguish what kind of mathematical object a Basic instance represents. Many parts of sympy are messy because it isn't easy to define or validate exactly what kind of object a Basic instance is.

At the moment different objects are distinguished based on subclassing at the Python level e.g.:
```python
    if isinstance(obj, MatrixExpr):
```
However this doesn't work if a class can represent different kinds of objects depending on its args e.g.:
```julia
In [61]: I = Integral(Matrix([[1, 2], [3, 4]]), x)                                                                                             

In [62]: I                                                                                                                                     
Out[62]: 
⌠          
⎮ ⎡1  2⎤   
⎮ ⎢    ⎥ dx
⎮ ⎣3  4⎦   
⌡          

In [63]: isinstance(I, MatrixExpr)                                                                                                             
Out[63]: False

In [64]: I.doit()                                                                                                                              
Out[64]: 
⎡ x   2⋅x⎤
⎢        ⎥
⎣3⋅x  4⋅x⎦

In [65]: isinstance(I.doit(), MatrixExpr)                                                                                                      
Out[65]: True
```
So far sympy has worked around this problem by introducing extra classes like `MatAdd`, `MatMul` etc so that we can have e.g. an `Add` that is a subclass of `MatrixExpr`. This is not scalable though as we will end up needing `MatrixIntegral`, `MatrixSum`, `MatrixPiecewise`, `MatrixSubs`, `VectorIntegral` and so on.

Another problem is that it is impossible using `isinstance` or any `is_` properties to establish conclusively that some object is e.g. an ordinary number (rather than a matrix, quaternion, dual number etc). Many functions are clearly not intended for arbitrary `Expr` but accept them anyway e.g.:
```julia
In [66]: erf(Matrix([[1, 2], [3, 4]]))                                                                                                         
Out[66]: 
   ⎛⎡1  2⎤⎞
erf⎜⎢    ⎥⎟
   ⎝⎣3  4⎦⎠
```
Maybe there is a generalisation of `erf` for matrices but I don't think that the current `erf` class was written with that in mind. It's not possible though for `erf` to validate or clearly document the kinds of arguments that it should accept which should be an expression representing a complex number or one of the infinities. The only way that `erf` could try to check for this is by checking for invalid inputs:
```python
class erf(Function):
    @classmethod
    def eval(cls, arg):
        if isinstance(arg, MatrixExpr):
            raise TypeError
        elif isinstance(arg, Vector):
            raise TypeError
        # This elif chain could never be exhaustive
```

I propose that every sympy object should have a `klass` attribute that identifies what kind of mathematical object it represents *semantically*. This would provide a way for an object to report that e.g. it represents a matrix even if it does not subclass any of the other matrix classes. There could be a `klass` for matrices called `MatrixKlass` and a `klass` for numbers called `NumberKlass`. The `Integral.klass` attribute could be a dynamic property that delegates to the `klass` of the integrand so if the integrand is a matrix then the integral is as well. Functions like `erf` could define valid inputs as being objects of klass `NumberKlass` and that would give them a way to validate their inputs. For example:
```julia
In [70]: I = Integral(Matrix([[1, 2], [3, 4]]), x)                                                                                             

In [71]: I                                                                                                                                     
Out[71]: 
⌠          
⎮ ⎡1  2⎤   
⎮ ⎢    ⎥ dx
⎮ ⎣3  4⎦   
⌡          

In [72]: I.klass 
MatrixKlass

In [73]: erf(Matrix([[1, 2], [3, 4]]))                                                                                                         
...
ValueError: erf is only defined for NumberKlass
```
A single check is sufficient to rule out all invalid possibilities without needing to exhaustively list the kinds of objects that are not accepted:
```python
class erf(Function):
    @classmethod
    def eval(cls, arg):
        # Maybe this check could be handled in the superclass...
        if arg.klass is not NumberKlass:
            raise TypeError
```

Unlike `isinstance` and `is_*` attributes the different klasses should be *mutually exclusive* (e.g. no object can be both a number and a matrix). This means that the `klass` attributes *partition* the set of all `Basic` instances. Some example klasses could be:
```
SetKlass
BooleanKlass
NumberKlass
PolyKlass
MatrixKlass
VectorKlass
...
```

The Klass object would provide a natural way to document what the expected properties and methods of each klass of objects is and could provide functions for working with those objects. For example `MatrixKlass` could provide a `shape` function that can get the shape of an object that is not a subclass of `MatrixExpr`:
```julia
In [75]: I                                                                                                                                     
Out[75]: 
⌠          
⎮ ⎡1  2⎤   
⎮ ⎢    ⎥ dx
⎮ ⎣3  4⎦   
⌡          

In [76]: MatrixKlass.shape(I)
(2, 2)
```

If we had `Klass` objects then it could be straight-forward to define symbols of any klass e.g.:
```julia
In [77]: x = Symbol('x', klass=SetKlass) 

In [zz]: x.klass
SetKlass
```
We wouldn't need to create a new Python class just to declare a symbol that semantically represents an object of some klass. The klass object could also define what properties (e.g. shape for MatrixSymbol) are required for any symbol of that klass.

The `Klass` object would also provide a natural scope for the old assumptions. The current predicates in the old assumptions are really only valid for `NumberKlass` even though the same predicates are used for all of `Basic`. If we had a `Klass` object then the predicates and their implication rules could be moved into the `Klass`. In #19474 I test moving these to `Expr` rather than `Basic` but really they don't even make sense for a lot of `Expr` instances (e.g. matrix, vector, quaternions, quantum operators, ...). Moving the old assumptions to the `Klass` would make it possible e.g. for matrix expressions to leverage the old assumptions system and its inference resolver with predicates like `is_symmetric`, `is_diagonal` etc. Otherwise at least the scope of the old assumptions system could be limited to only those objects where it actually makes sense.

As a transitional arrangement there would probably need to be an `UknownKlass` and perhaps an `UknownExprKlass` that would automatically be the klass of any `Basic` or `Expr` subclass that does not override the `klass` attribute/property.

Perhaps a better name than `klass` can be found...
