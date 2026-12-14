# 25386: Issue Assigning Part of a Symbolic Array

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25386](https://github.com/sympy/sympy/issues/25386) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-18 |
| **Updated** | 2023-07-19 |

## Body

Hello, apologies if this sort of post is out of place on your Github, but it is related to previous bug reports that I'm not sure have been resolved. However, this is more of a "is this possible in Sympy?" question than a bug report or bug fix submission, and its one I didnt find the answer to when searching the documentation. 

I have a recurrence relation that I would like to evaluate symbolically as a function of some input parameters. The details are worked out, but I'm running into problems implementing it. The sequence in question are the complex Fourier series components of $f_{n}(t) = (k + A cos(\omega t))^{n}$, which I can solve for the coefficient of the $m$ th mode in $f_{n}$ via the following recurrence relation:

$$c_{m}^{n+1}= k c_{m}^{n} + \frac{A}{2} \left( c_{m-1}^{n} + c_{n+1}^{n} \right)$$

Which I attempted to implement via the following code:


```
k, A = sp.symbols("k, A")

def polynomials_symbolic(n):
    if type(n) != int:
        raise Exception("n must be an integer") 
    
    if n < 0:
        raise Exception("n must be non-negative") 
    
    if n == 0:
        return sp.Array([1])
    
    old_coefficients = polynomials_symbolic(n-1)
    old_size = 2*n-1
    
    curr_coefficients = sp.MutableDenseNDimArray(np.zeros(2*n+1))
    
    curr_coefficients[0:old_size] += A/2 * old_coefficients
    curr_coefficients[1:old_size+1] += k * old_coefficients
    curr_coefficients[2:old_size+2] += A/2 * old_coefficients
    
    return curr_coefficients
```

But this code throws the following error

```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Input In [80], in <cell line: 1>()
----> 1 polynomials_symbolic(3)

Input In [79], in polynomials_symbolic(n)
     10 if n == 0:
     11     return sp.Array([1])
---> 13 old_coefficients = polynomials_symbolic(n-1)
     14 old_size = 2*n-1
     16 curr_coefficients = sp.MutableDenseNDimArray(np.zeros(2*n+1))

Input In [79], in polynomials_symbolic(n)
     10 if n == 0:
     11     return sp.Array([1])
---> 13 old_coefficients = polynomials_symbolic(n-1)
     14 old_size = 2*n-1
     16 curr_coefficients = sp.MutableDenseNDimArray(np.zeros(2*n+1))

Input In [79], in polynomials_symbolic(n)
     14 old_size = 2*n-1
     16 curr_coefficients = sp.MutableDenseNDimArray(np.zeros(2*n+1))
---> 18 curr_coefficients[0:old_size] += A/2 * old_coefficients
     19 curr_coefficients[1:old_size+1] += k * old_coefficients
     20 curr_coefficients[2:old_size+2] += A/2 * old_coefficients

File ~\anaconda3\lib\site-packages\sympy\tensor\array\dense_ndim_array.py:199, in MutableDenseNDimArray.__setitem__(self, index, value)
    197         self._array[self._parse_index(i)] = value[other_i]
    198 else:
--> 199     index = self._parse_index(index)
    200     self._setter_iterable_check(value)
    201     value = _sympify(value)

File ~\anaconda3\lib\site-packages\sympy\tensor\array\ndim_array.py:153, in NDimArray._parse_index(self, index)
    150 if self._loop_size == 0:
    151     raise ValueError("Index not valide with an empty array")
--> 153 if len(index) != self._rank:
    154     raise ValueError('Wrong number of array axes')
    156 real_index = 0

TypeError: object of type 'slice' has no len()
```

Ive found some other threads on similar topics, particularly #20410 and #18710. From reading, I know an issue is that slicing provides a copy and not a view, but I'm not sure how to actually solve the problem. Is this sort of manipulation not possible with Sympy? 

I know the Fourier series function is a thing in Sympy, but I (perhaps incorrectly) am assuming that a recurrence relation like what I have that is specialized to a specific problem will be significantly faster than the general implementation. Also, because I'm working with constructing a Floquet matrix, the different components will end up in different locations in a matrix, not just in a Fourier series expansion, so having the coefficients themselves will be preferable (even though I'm sure one can parse the Fourier series expression for the coefficients anyways and get what I'm looking for in a roundabout way).

Again, sorry if this is considered off-topic since it isn't a contribution or a bug report, but any help would be greatly appreciated.
