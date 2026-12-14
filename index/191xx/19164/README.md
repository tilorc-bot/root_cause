# 19164: POC: Global numerical equation solver

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19164](https://github.com/sympy/sympy/issues/19164) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2020-04-21 |
| **Updated** | 2022-06-03 |

## Body

This idea was previously suggested in #4218.

Since mpmath provides multiprecision interval arithmetic we can use it to implement the interval newton method for numerical solutions of algebraic equations:
https://en.wikipedia.org/wiki/Interval_arithmetic
https://en.wikipedia.org/wiki/Interval_arithmetic#Interval_Newton_method
https://en.wikipedia.org/wiki/Newton%27s_method#Interval_Newton's_method

This is different from ordinary Newton iteration as it *proves* the uniqueness or absence of roots to an equation in an interval. Combined with subdivision we can use this to find all roots within an interval. It can also be used to find all stationary points and hence global maxima/minima.

I have an implementation below that works for solving algebraic equations in a single real unknown. With that we can do things like:
```julia
In [3]: nsolve_interval(1 + x**2, '-inf', 'inf')  # prove no solution over the reals
Out[3]: []

In [20]: nsolve_interval(tan(x), -10, 10)  # provably find all roots in an interval
Out[20]: [-9.42478, -6.28319, -3.14159, 0.0, 3.14159, 6.28319, 9.42478]
```
There are some equations that it struggles with particularly where many derivatives are zero at the root and the derivative is a sum of terms of alternate sign:
```julia
In [28]: nsolve_interval(sin(x)**2 - x**2, -10, 10)                                                                               
^C---------------------------------------------------------------------------
KeyboardInterrupt
```
Other examples are those with infinite roots in the interval:
```julia
In [22]: nsolve_interval(sin(1/x), -10, 10)  # infinite roots
^C---------------------------------------------------------------------------
KeyboardInterrupt

In [27]: nsolve_interval(sin(1/x), 0.01, 1)  # finite roots are fine
Out[27]: 
[0.01027, 0.01061, 0.01097, 0.01137, 0.01179, 0.01224, 0.01273, 0.01326, 0.01384, 0.01447, 0.01516, 0.01591, 0.01675, 0.01768, 0
.01872, 0.01989, 0.02122, 0.02274, 0.02449, 0.02653, 0.02894, 0.03183, 0.03537, 0.03979, 0.04547, 0.05305, 0.06366, 0.07958, 0.1
061, 0.15915, 0.31831]
```

The bulk of the implementation is actually implementing a multi-interval class over the top of mpmath's interval class (the algorithm struggles when working only with intervals rather than unions of intervals). Maybe that is something that is more widely useful than just in this method.

It is possible to extend the method to handle equations over the complex numbers and also multivariate systems of equations. Interval Newton can also be combined with other methods such as bisection or ordinary Newton iteration because it can prove that an interval contains precisely one root.

Is this something that we want and if so where should it go?

<details><summary>CLICK ME TO SEE THE CODE</summary>
<p>

```python
from mpmath import iv, mpf
from operator import attrgetter
from itertools import chain, starmap

from sympy.utilities.iterables import cartes
from sympy import Symbol, lambdify, floor, ceiling, log, Float

import math


class IntervalDomainError(ValueError):
    """Raised when an operation gives a result ouside of the domain"""
    pass


IV_FUNCS = {
 'arg', 'cos', 'cot', 'csc', 'exp', 'factorial', 'gamma', 'im', 'log',
 'loggamma', 're', 'sec', 'sin', 'sinc', 'sqrt', 'tan',
}

IV_NAMESPACE = {name: getattr(iv, name) for name in IV_FUNCS}

IV_NAMESPACE.update({
    'abs': iv.fabs,
    'conjugate': iv.conj,
})

IV_NAMESPACE = {name: lambda iu, f=func: make_interval(iu).applyfunc(f) for name, func in IV_NAMESPACE.items()}

def iv_tan(x):
    tanx = iv.tan(x)
    if tanx == iv.mpf(['-inf', 'inf']) and x.delta < iv.pi:
        na = floor(mpf(((2*x.a)/iv.pi).a))
        nb = ceiling(mpf(((2*x.b)/iv.pi).b))
        if na % 2 == 0 and nb != na:
            return [iv.mpf([iv.tan(x.a).a, 'inf']), iv.mpf(['-inf', iv.tan(x.b).b])]
    return [tanx]

def iu_tan(x):
    return x.from_intervals(chain.from_iterable(map(iv_tan, x._intervals)))


IV_NAMESPACE['tan'] = iu_tan


class IntervalUnion:
    """Represents a union of real closed intervals

    Explanation
    ===========

    The ``IntervalUnion`` class implements floating point real interval
    arithmetic. Although floating point is used for the end points of the
    interval, outer rounding ensures that calculations have exactness
    guarantees that are not normally provided with floating point.
    For example if ``I1`` and ``I2`` are two intervals then ``I3 = I1*I2`` is
    an interval such that for all ``x`` in ``I1`` and all ``y`` in ``I2`` the
    product ``x*y`` is guaranteed to be in ``I3``. Interval arithmetic of this
    type can compute intervals that are wider than necessary but can guarantee
    that the true result lies within the interval.

    Practical usage of interval arithmetic requires working with unions of
    intervals as elementary algebraic objects. ``IntervalUnion`` implements a
    union of intervals using mpmath's iv.mpf/mpi type for the elementary
    intervals.

    The ``IntervalUnion`` class is intended for numerical floating point
    evaluation and does not support symbolic end points. All interval
    boundaries will be converted to ``mpf`` floats internally.

    Examples
    ========

    >>> I1 = IntervalUnion([2, 3])
    >>> I1
    IntervalUnion([2.0, 3.0])
    >>> 2 * I1
    IntervalUnion([4.0, 6.0])

    Note that in binary operations distinct intervals are always treated as
    unrelated so exponentiation and multiplication need not give the same
    results:

    >>> I2 = IntervalUnion([-1, 1])
    >>> I2 * I2
    IntervalUnion([-1.0, 1.0])
    >>> I2 ** 2
    IntervalUnion([0.0, 1.0])

    Strings are also accepted for the end points as well as ``int/float``
    which can be used to specify a number that would overflow normal floating
    point. Strings can also be used to specify infinite end points:

    >>> I3 = IntervalUnion(['1e100', 'inf'])
    >>> I3
    IntervalUnion([9.9999999999999982164e+99, +inf])
    >>> I3 ** 2
    IntervalUnion([9.999999999999996298e+199, +inf])

    A union of intervals is created by passing multiple ranges. Unions are
    naturally created when dividing by an interval that includes zero.

    >>> IntervalUnion([1, 2], [3, 4])
    IntervalUnion([1.0, 2.0], [3.0, 4.0])
    >>> 1 / IntervalUnion([-1, 1])
    IntervalUnion([-inf, -1.0], [1.0, +inf])

    Zero-width intervals can be created. Outer rounding in arithmetic ensures
    that the correct result with no rounding error will always be within the
    resulting interval:

    >>> I4 = IntervalUnion(1)
    >>> I4
    IntervalUnion([1.0, 1.0])
    >>> I4 / 3
    IntervalUnion([0.33333333333333331483, 0.33333333333333337034])

    The basic algebraic operations ``+``, ``-``, ``*`` and ``/`` are fully
    supported for all unions of intervals including intervals containing zero
    or with infinite end points. Exponentiation with a negative base is
    problematic though. The operation ``I1 ** I2`` is defined only where the
    base is strictly non-negative or the exponent is a simple integer:

    >>> IntervalUnion([-1, 1]) ** 2
    IntervalUnion([0.0, 1.0])
    >>> IntervalUnion([0, 1]) ** IntervalUnion([0, 1])
    IntervalUnion([0.0, 1.0])
    >>> IntervalUnion([-1, 1]) ** IntervalUnion([1, 2])
    Traceback (most recent call last):
    ...
    IntervalDomainError: Negative base to non-integer power

    See Also
    ========

    Interval: exact open/closed intervals with symbolic boundaries
    ImageSet: arithmetic with exact sets (e.g. Interval)

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Interval_arithmetic
    .. [2] https://en.wikipedia.org/wiki/Newton%27s_method
    """

    def __new__(cls, *intervals):
        return cls.from_intervals(intervals)

    @classmethod
    def from_intervals(cls, intervals):
        """Construct a new IntervalUnion from an iterable of intervals."""
        obj = super().__new__(cls)
        obj._intervals = cls.flatten(map(iv.mpf, intervals))
        return obj

    @property
    def intervals(self):
        return [self.from_intervals([interval]) for interval in self._intervals]

    @classmethod
    def flatten(cls, intervals):
        """Canonicalise a union of intervals.

        Explanation
        ===========

        This method is used as part of constructing an ``IntervalUnion``. The
        list of intervals provided is sorted and merged to produce a minimal,
        canonical representation for the union of intervals.

        Examples
        ========

        >>> IntervalUnion.flatten([iv.mpf([1, 2]), iv.mpf([2, 3])])
        [[1.0, 3.0]]
        >>> IntervalUnion.flatten([iv.mpf([3, 4]), iv.mpf([1, 2])])
        [[1.0, 2.0], [3.0, 4.0]]
        """
        intervals = sorted(intervals, key=attrgetter('a'))
        if not intervals:
            return []
        newintervals = [intervals[0]]
        for interval in intervals[1:]:
            if newintervals[-1].b >= interval.a:
                if newintervals[-1].b < interval.b:
                    newintervals[-1] = iv.mpf([newintervals[-1].a, interval.b])
            else:
                newintervals.append(interval)
        return newintervals

    def applyfunc(self, func):
        return self.from_intervals(map(func, self._intervals))

    def intersect(self, other):
        """Intersection between two IntervalUnions.

        Examples
        ========

        >>> IntervalUnion([1, 5]).intersect(IntervalUnion([2, 3], [4, 6]))
        IntervalUnion([2.0, 3.0], [4.0, 5.0])
        >>> IntervalUnion([1, 5]) & IntervalUnion([2, 3], [4, 6])
        IntervalUnion([2.0, 3.0], [4.0, 5.0])
        """
        # loop through both (sorted) unions simultaneously to avoid the
        # quadratic cost of all-to-all comparison.
        def intersections():
            it1 = iter(self._intervals)
            it2 = iter(other._intervals)
            int1 = next(it1, None)
            int2 = next(it2, None)
            while int1 is not None and int2 is not None:
                if int1.a > int2.b:
                    int2 = next(it2, None)
                elif int2.a > int1.b:
                    int1 = next(it1, None)
                else:
                    a = max(int1.a, int2.a)
                    b = min(int1.b, int2.b)
                    yield iv.mpf([a, b])
                    if int1.b <= int2.b:
                        int1 = next(it1, None)
                    else:
                        int2 = next(it2, None)
        return self.from_intervals(intersections())

    def contains(self, number):
        return any(number in interval for interval in self._intervals)

    @property
    def mid(self):
        return self.from_intervals(interval.mid for interval in self._intervals)

    def inverse(self):
        newintervals = []
        for interval in self._intervals:
            newintervals.extend(self._inverse(interval))
        return self.from_intervals(newintervals)

    def __repr__(self):
        return 'IntervalUnion(%s)' %  ', '.join(map(str, self._intervals))

    #-------------------------------------------------------------------
    #                 Special Methods
    #-------------------------------------------------------------------

    def __eq__(self, other):
        if isinstance(other, IntervalUnion):
            return self._intervals == other._intervals
        return NotImplemented

    def _handle_op(self, other, func):
        if isinstance(other, (int, float, mpf, iv.mpf)):
            pairs = ((i, other) for i in self._intervals)
        elif isinstance(other, IntervalUnion):
            pairs = cartes(self._intervals, other._intervals)
        else:
            return NotImplemented
        intervals = starmap(func, pairs)
        return self.from_intervals(intervals)

    def __mul__(self, other):
        return self._handle_op(other, lambda a, b: a * b)

    def __rmul__(self, other):
        return self._handle_op(other, lambda a, b: b * a)

    def __add__(self, other):
        return self._handle_op(other, lambda a, b: a + b)

    def __radd__(self, other):
        return self._handle_op(other, lambda a, b: b + a)

    def __sub__(self, other):
        return self._handle_op(other, lambda a, b: a - b)

    def __rsub__(self, other):
        return self._handle_op(other, lambda a, b: b - a)

    def __neg__(self):
        return self.from_intervals(map(lambda a: -a, self._intervals))

    @classmethod
    def _inverse(cls, interval):
        a = interval.a
        b = interval.b
        if not a < 0 < b:
            return [1 / interval]
        else:
            return [iv.mpf(['-inf', 1/a]), iv.mpf([1/b, 'inf'])]

    def __truediv__(self, other):
        if isinstance(other, (int, float, mpf)):
            return self.from_intervals(i / other for i in self._intervals)
        elif isinstance(other, IntervalUnion):
            return self * other.inverse()
        return NotImplemented

    def __rtruediv__(self, other):
        return other * self.inverse()

    def __pow__(self, other):
        if not isinstance(other, (int, IntervalUnion)):
            return NotImplemented
        if any(interval.a < 0 for interval in self._intervals):
            if isinstance(other, IntervalUnion):
                raise IntervalDomainError("Negative base to non-integer power")
            elif other < 0:
                self = self.inverse()
                other = -other
        return self._handle_op(other, lambda a, b: a ** b)

    def __rpow__(self, other):
        if not isinstance(other, (int, mpf, float)):
            return NotImplemented
        if other < 0:
            raise IntervalDomainError("Negative base to non-integer power")
        return self._handle_op(other, lambda a, b: b ** a)

    def __and__(self, other):
        if not isinstance(other, IntervalUnion):
            return NotImplemented
        return self.intersect(other)

    def __contains__(self, number):
        return self.contains(number)


def newton1(f, fp, x0):
    if 0 not in make_interval(f(x0)):
        return IntervalUnion()
    fpx = make_interval(fp(x0))
    fpinv = fpx.inverse()
    if any(iv.isinf(i.a) or iv.isinf(i.b) for i in fpx._intervals):
        return x0
    Nk = (x0.mid - f(x0.mid) * fpinv)
    #if (len(Nk._intervals) == 1 and Nk._intervals[0].a > x0._intervals[0].a and
    #                                Nk._intervals[0].b < x0._intervals[0].b):
    #    print('%.3e' % mpf(Nk._intervals[0].delta))
    return x0 & Nk


def newton(f, fp, x0, tol):
    assert len(x0.intervals) == 1
    interval = x0._intervals[0]
    while interval.delta > tol:
        x0new = newton1(f, fp, x0)
        if x0new != x0 and len(x0new._intervals) == 1:
            x0 = x0new
            interval = x0._intervals[0]
            continue

        if len(x0new._intervals) == 0:
            return []
        elif len(x0new._intervals) > 1:
            newintervals = x0new.intervals
        elif x0new == x0:
            newintervals = [
                IntervalUnion([interval.a, interval.mid]),
                IntervalUnion([interval.mid, interval.b]),
            ]
        else:
            raise RuntimeError

        sols = []
        for xi in newintervals:
            sols.extend(newton(f, fp, xi, tol))
        return sols
    else:
        if 0 in f(x0):
            return [x0]
        else:
            return []


def make_interval(x):
    if not isinstance(x, IntervalUnion):
        x = IntervalUnion(iv.mpf([x, x]))
    return x


def nsolve_interval(expr, a, b, tol=1e-5):
    from sympy import horner
    x, = expr.free_symbols
    f = lambdify(x, expr, IV_NAMESPACE)
    fp = lambdify(x, expr.diff(x), IV_NAMESPACE)
    X = IntervalUnion([a, b])

    sol = newton(f, fp, X, tol)

    sol = IntervalUnion.from_intervals(chain.from_iterable(X._intervals for X in sol))

    ndigits = floor(-log(tol)/log(10))

    return [round(Float(interval.mid), ndigits) for interval in sol._intervals]


# -----------------------------------------------------------

from sympy.testing.pytest import raises

IU = IntervalUnion

def ivlist(*bounds):
    return [iv.mpf(b) for b in bounds]

def test_IntervalUnion():
    assert IU()._intervals == []
    assert IU([1, 2])._intervals == ivlist([1, 2])
    assert IU([1, 2], [3, 4])._intervals == ivlist([1, 2], [3, 4])
    assert IU([1, 'inf'])._intervals == ivlist([1, 'inf'])
    assert IU(1)._intervals == ivlist([1, 1])
    raises(AssertionError, lambda: IU([2, 1]))

def test_IntervalUnion_flatten():
    assert IU([1, 2], [-1, 0])._intervals == ivlist([-1, 0], [1, 2])
    assert IU([1, 3], [2, 4])._intervals == ivlist([1, 4])

def test_IntervalUnion_repr():
    assert repr(IU()) == 'IntervalUnion()'
    assert repr(IU([1, 2])) == 'IntervalUnion([1.0, 2.0])'
    assert repr(IU([1, 2], [3, 4])) == 'IntervalUnion([1.0, 2.0], [3.0, 4.0])'

def test_IntervalUnion_eq():
    assert (IU([1, 2]) == IU([1, 2])) is True
    assert (IU([1, 2]) == IU([1, 3])) is False
    assert (IU([1, 1]) == 1) is False

def test_IntervalUnion_intersect():
    def ti(x, y, xny):
        return x.intersect(y) == y.intersect(x) == x & y == y & x == xny

    assert ti(IU(), IU([1, 2]), IU())
    assert ti(IU(), IU([1, 2]), IU())
    assert ti(IU([1, 2]), IU([1, 2]), IU([1, 2]))
    assert ti(IU([1, 3]), IU([2, 4]), IU([2, 3]))
    assert ti(IU([1, 2]), IU([0, 3]), IU([1, 2]))
    assert ti(IU([1, 2], [3, 4]), IU([0, 4]), IU([1, 2], [3, 4]))
    assert ti(IU([1, 2], [3, 4]), IU([0, 2]), IU([1, 2]))
    assert ti(IU([1, 2], [3, 4]), IU([0, 3.5]), IU([1, 2], [3, 3.5]))
    assert ti(IU([1, 2], [3, 4]), IU([1.5, 3.5]), IU([1.5, 2], [3, 3.5]))
    assert ti(IU([1, 2], [3, 4]), IU([0, 3]), IU([1, 2], [3, 3]))
    assert ti(IU([1, 2]), IU([1.5, 'inf']), IU([1.5, 2]))
    assert ti(IU([1, 2], [3, 4]), IU([5, 6]), IU())

    raises(TypeError, lambda: IU([1, 2]) & [])
    raises(TypeError, lambda: [] & IU([1, 2]))

def test_IntervalUnion_mul():
    assert IU([1, 2]) * IU([2, 3]) == IU([2, 6])
    assert IU([-1, 1]) * IU([-1, 1]) == IU([-1, 1])
    assert 2 * IU([1, 2]) == IU([1, 2]) * 2 == IU([2, 4])
    raises(TypeError, lambda: IU([1, 2]) * [])

def test_IntervalUnion_add():
    assert IU([1, 2]) + 1 == 1 + IU([1, 2]) == IU([2, 3])
    assert IU([1, 2]) + IU([0, 1]) == IU([0, 1]) + IU([1, 2]) == IU([1, 3])

def test_IntervalUnion_sub():
    assert IU([1, 2]) - 1 == IU([0, 1])
    assert 1 - IU([1, 2]) == IU([-1, 0])
    assert IU([2, 3]) - IU([1, 2]) == IU([0, 2])

def test_IntervalUnion_neg():
    assert -IU([1, 2]) == IU([-2, -1])

def test_IntervalUnion_div():
    assert IU([1, 2]) / 2 == IU([0.5, 1])
    assert 2 / IU([1, 2]) == IU([1, 2])
    assert IU([1, 2]) / IU([1, 2]) == IU([0.5, 2])

    assert 1 / IU([2, 'inf']) == IU([0, 0.5])
    assert 1 / IU(['-inf', -2]) == IU([-0.5, 0])
    assert 1 / IU([0, 0.5]) == IU([2, 'inf'])
    assert 1 / IU([-0.5, 0]) == IU(['-inf', -2])

    assert 1 / IU([-4, 2]) == IU(['-inf', -0.25], [0.5, 'inf'])
    assert 1 / IU([0, 2]) == IU([0.5, 'inf'])
    assert 1 / IU([-2, 0]) == IU(['-inf', -0.5])

    raises(TypeError, lambda: IU([1, 2]) / [])

def test_IntervalUnion_pow():
    assert IU([0, 1]) ** 2 == IU([0, 1])
    assert IU([2, 4]) ** 2 == IU([4, 16])
    assert IU([0, 1]) ** -1 == IU([1, 'inf'])
    assert IU([-1, 0]) ** 2 == IU([0, 1])
    assert IU([-1, 0]) ** -1 == IU(['-inf', -1])
    assert IU([-1, 0]) ** -2 == IU([1, 'inf'])
    assert IU([-1, 1]) ** -1 == IU(['-inf', -1], [1, 'inf'])

    assert 1 ** IU([0, 1]) == IU([1, 1])
    assert 2 ** IU([0, 1]) == IU([1, 2])

    assert IU([2, 3]) ** IU([1, 2]) == IU([1.999999999999999778, 9])
    assert IU([0, 1]) ** IU([0, 1]) == IU([0, 1])
    raises(ValueError, lambda: IU([-1, 1]) ** IU([1, 2]))
    raises(ValueError, lambda: (-1) ** IU([1, 2]))

    raises(TypeError, lambda: IU([1, 2]) ** [])
    raises(TypeError, lambda: [] ** IU([1, 2]))


def test_nsolve():
    x = Symbol('x')
    assert nsolve_interval(x**2 - 1, -2, 2) == [-1.0, 1.0]
```

</p>
</details>

Modifications are suggested [here](https://github.com/sympy/sympy/issues/19164#issuecomment-855313813).
