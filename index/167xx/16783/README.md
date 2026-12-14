# 16783: Inputting vectors to Poisson density function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16783](https://github.com/sympy/sympy/issues/16783) |
| **State** | open |
| **Labels** | `matrices`, `stats` |
| **Opened** | 2019-05-07 |
| **Updated** | 2020-08-04 |

## Body

This issue is in regard to a vector input to a density function of a RandomSymbol for example the Exponential or Normal probability functions.  It works if a single number is given, for example:
```python
density(sy.stats.Exponential('Z', 1))(1).evalf()
```
 gives 0.367879.  However, the following numpy vector input, [0, 1]:
```python
density(sy.stats.Exponential('Z', 1))(arange(2)).evalf()
```
reports the following error:
```
AttributeError: 'ImmutableDenseNDimArray' object has no attribute '_to_mpmath'
```
FYI:  If a Matrix vector is input, the following error is reported.  I'm not worried about that case.
```
cannot add <class 'sympy.matrices.dense.MutableDenseMatrix'> and 
     <class 'sympy.core.numbers.Zero>
```

The following Python code demonstrates this problem in more detail for sympy __version__ 1.3:
```python
from numpy import arange
import sympy as sy
from sympy.stats import density
from sympy.matrices.dense import Matrix
import sys

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
def evalf(Z, y):
    '''
        Break down vector into individual values to demonstrate one work around
        to how density(Z)(x).evalf() could be improved.
    '''
    result = []
    for a in y:
        result.append(density(Z)(a).evalf())
    return result
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
def test(Z):
    '''
        Demonstrate how current sympy 1.3 density function can be used
        but the error that occurs with a vector input
    '''
    try:
        print('density(Z)=', density(Z))
        print('density(Z)(1)=', density(Z)(1))
        print('density(Z)(1).evalf()=', density(Z)(1).evalf())
        x = arange(2)
        print('x=', x)
        print('density(Z)(x)=', density(Z)(x))  # This works
        print("Here's a better way for the evalf() function to report the results:")
        print('density(Z)(x).evalf()=', evalf(Z, x))
        print("Here's where the error occurs:")
        print('density(Z)(x).evalf()=')
        print(density(Z)(x).evalf())  # This doesn't work
    except:
        # Error reported:
        #   (<class 'AttributeError'>, 
        #    AttributeError("'ImmutableDenseNDimArray' object has no attribute '_to_mpmath'"))
        print(sys.exc_info()[:2])
        print(20*'..')
        return
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
test(sy.stats.Exponential('Z', 1))
Zn = sy.stats.Normal('Z', 0, 1)
test(Zn)
```
Here's the results from the above program running:
```
density(Z)= ExponentialDistribution(1)
density(Z)(1)= exp(-1)
density(Z)(1).evalf()= 0.367879441171442
x= [0 1]
density(Z)(x)= exp([0, -1])
Here's a better way for the evalf() function to report the results:
density(Z)(x).evalf()= [1.00000000000000, 0.367879441171442]
Here's where the error occurs:
density(Z)(x).evalf()=
(<class 'AttributeError'>, AttributeError("'ImmutableDenseNDimArray' object has no attribute '_to_mpmath'"))
........................................
density(Z)= NormalDistribution(0, 1)
density(Z)(1)= sqrt(2)*exp(-1/2)/(2*sqrt(pi))
density(Z)(1).evalf()= 0.241970724519143
x= [0 1]
density(Z)(x)= sqrt(2)*exp([0, -1/2])/(2*sqrt(pi))
Here's a better way for the evalf() function to report the results:
density(Z)(x).evalf()= [0.398942280401433, 0.241970724519143]
Here's where the error occurs:
density(Z)(x).evalf()=
(<class 'AttributeError'>, AttributeError("'ImmutableDenseNDimArray' object has no attribute '_to_mpmath'"))
........................................
```
