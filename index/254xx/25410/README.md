# 25410: Using DomainMatrix for operations with integer/rational matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25410](https://github.com/sympy/sympy/issues/25410) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-22 |
| **Updated** | 2023-07-27 |

## Body

This issue is to discuss making `Matrix` faster by making use of `DomainMatrix` routines, particularly in the case where the entries in the matrix are only integers or rational numbers. See also gh-25403 which discusses more complicated matrices but the case of integers and rationals that I will discuss here is a lot easier.

Over a long period of time there has been work to create the DomainMatrix class which exists in parallel to the more commonly used Matrix class. The DomainMatrix class makes many things much faster and is already used by Matrix for some operations. In fact every Matrix internally is represented as a sparse DomainMatrix.

The primary difference between DomainMatrix and Matrix is that a Matrix holds its elements as arbitrary expressions (`Expr`) whereas a DomainMatrix has an associated "domain" which is analogous to e.g. the `dtype` of a NumPy array. The domains are things like `ZZ` for integers, `QQ` for rationals, `QQ[x]` for polynomials in `x` with rational coefficients etc. A DomainMatrix can only hold internal expressions that match its expected domain.

The internal representation of Matrix is a sparse DomainMatrix with the domain being either `ZZ`, `QQ` or `EXRAW`. Here `EXRAW` just means that the expressions are represented as `Expr` and is used if the entries of the matrix are not all integers or rational numbers. Some matrix operations such as adding and multiplying matrices will use the DomainMatrix routines making them faster than the previous Matrix code. Many of the particularly slow operations like inverse, determinant etc still use slower Matrix routines even though faster DomainMatrix routines could be used instead.

Since gh-25336 we can convert any Matrix to a DomainMatrix with the `to_DM()` method and we can also convert it back to `Matrix` using the `to_Matrix()` method:
```python
In [62]: M = randMatrix(5)

In [63]: M
Out[63]: 
⎡61  30  13  0   81⎤
⎢                  ⎥
⎢38  63  22  69  15⎥
⎢                  ⎥
⎢47  93  29  73  48⎥
⎢                  ⎥
⎢71  52  58  85  2 ⎥
⎢                  ⎥
⎣98  4   6   42  56⎦

In [64]: M.to_DM()
Out[64]: DomainMatrix({0: {0: 61, 1: 30, 2: 13, 4: 81}, 1: {0: 38, 1: 63, 2: 22, 3: 69, 4: 15}, 2: {0: 47, 1: 93, 2: 29, 3: 73, 4: 48}, 3: {0: 71, 1: 52, 2: 58, 3: 85, 4: 2}, 4: {0: 98, 1: 4, 2: 6, 3: 42, 4: 56}}, (5, 5), ZZ)

In [65]: M.to_DM().to_Matrix()
Out[65]: 
⎡61  30  13  0   81⎤
⎢                  ⎥
⎢38  63  22  69  15⎥
⎢                  ⎥
⎢47  93  29  73  48⎥
⎢                  ⎥
⎢71  52  58  85  2 ⎥
⎢                  ⎥
⎣98  4   6   42  56⎦
```
We can use that already to compare the timings of some matrix operations:
```python
In [68]: %time print(repr(M.inv()))
Matrix([
[  980269/8209472,   2490561/8209472,  -1886581/8209472,  -86677/4104736,  -461743/8209472],
[  486511/4104736,  3691105/12314208, -2617333/12314208, -165589/6157104, -844543/12314208],
[ -113483/2052368,   -396983/2052368,    260931/2052368,   38187/1026184,    44097/2052368],
[-1082581/8209472,  -2442633/8209472,   1886429/8209472,   82077/4104736,   597351/8209472],
[ -924401/8209472, -7596415/24628416,  5698507/24628416, 244939/12314208, 1583857/24628416]])
CPU times: user 32.2 ms, sys: 1 µs, total: 32.2 ms
Wall time: 32.1 ms

In [69]: %time print(repr(M.to_DM().to_field().inv().to_Matrix()))
Matrix([
[  980269/8209472,   2490561/8209472,  -1886581/8209472,  -86677/4104736,  -461743/8209472],
[  486511/4104736,  3691105/12314208, -2617333/12314208, -165589/6157104, -844543/12314208],
[ -113483/2052368,   -396983/2052368,    260931/2052368,   38187/1026184,    44097/2052368],
[-1082581/8209472,  -2442633/8209472,   1886429/8209472,   82077/4104736,   597351/8209472],
[ -924401/8209472, -7596415/24628416,  5698507/24628416, 244939/12314208, 1583857/24628416]])
CPU times: user 2.38 ms, sys: 7 µs, total: 2.38 ms
Wall time: 2.5 ms
```
This example shows that while computing the inverse of a matrix using the `Matrix.inv()` method takes 32 milliseconds we can compute the exact same result in 2.5 milliseconds with `DomainMatrix`. This difference is typical for many operations and in fact becomes much more significant for larger matrices. Other operations can also use DomainMatrix e.g.:
```python
In [74]: %time M.det()
CPU times: user 13 ms, sys: 0 ns, total: 13 ms
Wall time: 12.9 ms
Out[74]: 49256832

In [75]: %time M.to_DM().det()
CPU times: user 126 µs, sys: 0 ns, total: 126 µs
Wall time: 130 µs
Out[75]: mpz(49256832)

In [76]: %time M.charpoly()
CPU times: user 25.1 ms, sys: 4 µs, total: 25.1 ms
Wall time: 24.2 ms
Out[76]: 
PurePoly(lambda**5 - 294*lambda**4 + 13783*lambda**3 + 324981*lambda**2 + 31061016*lambda - 49256832, lambda, domain='ZZ')

In [77]: %time M.to_DM().charpoly()
CPU times: user 264 µs, sys: 1e+03 ns, total: 265 µs
Wall time: 270 µs
Out[77]: [mpz(1), mpz(-294), mpz(13783), mpz(324981), mpz(31061016), mpz(-49256832)]

In [79]: %time print(M.LUdecomposition())
(Matrix([
[    1,          0,         0,               0, 0],
[38/61,          1,         0,               0, 0],
[47/61,   1421/901,         1,               0, 0],
[71/61,  1042/2703, -1913/150,               1, 0],
[98/61, -2696/2703,     26/75, -489878/1583857, 1]]), Matrix([
[61,      30,     13,             0,               81],
[ 0, 2703/61, 848/61,            69,         -2163/61],
[ 0,       0, -50/17,    -32276/901,        37404/901],
[ 0,       0,      0, -1583857/3975,      597351/1325],
[ 0,       0,      0,             0, 24628416/1583857]]), [])
CPU times: user 20.7 ms, sys: 3 µs, total: 20.7 ms
Wall time: 20.3 ms

In [81]: %time print(M.to_DM().to_field().lu())
(DomainMatrix({0: {0: 1}, 1: {0: 38/61, 1: 1}, 2: {0: 47/61, 1: 1421/901, 2: 1}, 3: {0: 71/61, 1: 1042/2703, 2: -1913/150, 3: 1}, 4: {0: 98/61, 1: -2696/2703, 2: 26/75, 3: -489878/1583857, 4: 1}}, (5, 5), QQ), DomainMatrix({0: {0: 61, 1: 30, 2: 13, 4: 81}, 1: {1: 2703/61, 2: 848/61, 3: 69, 4: -2163/61}, 2: {2: -50/17, 3: -32276/901, 4: 37404/901}, 3: {3: -1583857/3975, 4: 597351/1325}, 4: {4: 24628416/1583857}}, (5, 5), QQ), [])
CPU times: user 1.29 ms, sys: 0 ns, total: 1.29 ms
Wall time: 1.31 ms
```

Specifically in the case of matrices of integers and rationals the output from any DomainMatrix operation will always be identical to the output of the corresponding Matrix operation except that usually it will be computed much faster. Since the only difference is speed we should make it so that Matrix methods will use the DomainMatrix methods at least by default when the domains are ZZ or QQ. For other more complicated domains it is possible that the exact form of the output of a DomainMatrix method might be different from the Matrix method which makes the question more complicated but for ZZ and QQ the decision is mostly a no-brainer: the Matrix method should just call the faster DomainMatrix method to get the same result more quickly.

The above example shows a 10x speedup for inverting a 5x5 matrix of integers. The difference is *much* more significant for larger matrices and this is true of many operations. Here is some code comparing the time taken to compute the inverse of small dense matrices with small integer entries up to around 20x20:
```python
import time
from sympy import *

def format_time_secs(t):
    """Format a time in seconds with appropriate units."""
    if t < 1e-6:
        return f'{t*1e9:.1f} ns'
    elif t < 1e-3:
        return f'{t*1e6:.1f} us'
    elif t < 1:
        return f'{t*1e3:.1f} ms'
    else:
        return f'{t:.1f} s'

def time_func(func):
    start = time.time()
    result = func()
    end = time.time()
    return result, end - start

for n in range(1, 20):
    M = randMatrix(n)
    obj = f'{n}x{n} matrix'
    M1, t1 = time_func(lambda: M.inv())
    M2, t2 = time_func(lambda: M.to_DM().to_field().inv().to_Matrix())
    xtimes = int(t1/t2)
    t1 = format_time_secs(t1)
    t2 = format_time_secs(t2)
    assert M1 == M2
    print(f'{n}x{n} matrix inverse: Matrix: {t1}, DM: {t2} ({xtimes}x faster)')
```
The output of that script is (note that I have gmpy2 installed which also makes DomainMatrix faster):
```
1x1 matrix inverse: Matrix: 1.2 ms, DM: 167.4 us (7x faster)
2x2 matrix inverse: Matrix: 2.4 ms, DM: 201.0 us (11x faster)
3x3 matrix inverse: Matrix: 7.2 ms, DM: 339.5 us (21x faster)
4x4 matrix inverse: Matrix: 9.7 ms, DM: 233.9 us (41x faster)
5x5 matrix inverse: Matrix: 10.7 ms, DM: 324.5 us (32x faster)
6x6 matrix inverse: Matrix: 19.0 ms, DM: 519.3 us (36x faster)
7x7 matrix inverse: Matrix: 23.7 ms, DM: 1.5 ms (16x faster)
8x8 matrix inverse: Matrix: 61.3 ms, DM: 757.2 us (80x faster)
9x9 matrix inverse: Matrix: 48.7 ms, DM: 1.1 ms (44x faster)
10x10 matrix inverse: Matrix: 60.9 ms, DM: 1.2 ms (49x faster)
11x11 matrix inverse: Matrix: 92.0 ms, DM: 1.7 ms (53x faster)
12x12 matrix inverse: Matrix: 161.4 ms, DM: 2.0 ms (79x faster)
13x13 matrix inverse: Matrix: 322.9 ms, DM: 2.7 ms (118x faster)
14x14 matrix inverse: Matrix: 880.6 ms, DM: 3.3 ms (264x faster)
15x15 matrix inverse: Matrix: 2.0 s, DM: 4.1 ms (482x faster)
16x16 matrix inverse: Matrix: 8.9 s, DM: 6.2 ms (1428x faster)
17x17 matrix inverse: Matrix: 34.7 s, DM: 6.0 ms (5824x faster)
18x18 matrix inverse: Matrix: 65.8 s, DM: 7.5 ms (8710x faster)
^C---------------------------------------------------------------------------
KeyboardInterrupt
```
I interrupted the script because I didn't want to wait for Matrix.inv to compute the inverse of a 19x19 matrix. You can see that it took 1 minute to invert a 18x18 matrix. At all sizes DomainMatrix is faster but the difference increases as the matrix gets larger. By 18x18 DomainMatrix is about 10000x faster which is clearly a big difference. In fact this is not even the fastest DomainMatrix method for this operation because since gh-25346 there are fraction-free methods that would be faster for this case.

Also notice that in this particular example the Matrix method appears to have exponential runtime e.g. the time to invert a `n x n` matrix scales worse than `2^n` whereas for DomainMatrix it is more like `n^3` so this is actually a completely different big-O characteristic.

Taking out the matrix times I will just time DomainMatrix with much larger matrices so we can see how it scales:
```python
for n in range(1, 20):
    n = 10*n
    M = randMatrix(n)
    obj = f'{n}x{n} matrix'
    M1, t1 = time_func(lambda: M.to_DM().to_field().inv().to_Matrix())
    t1 = format_time_secs(t1)
    print(f'{n}x{n} matrix inverse: DM: {t1}')
```
The output is:
```
10x10 matrix inverse: DM: 1.3 ms
20x20 matrix inverse: DM: 11.7 ms
30x30 matrix inverse: DM: 49.0 ms
40x40 matrix inverse: DM: 148.0 ms
50x50 matrix inverse: DM: 363.3 ms
60x60 matrix inverse: DM: 763.8 ms
70x70 matrix inverse: DM: 1.5 s
80x80 matrix inverse: DM: 2.5 s
90x90 matrix inverse: DM: 4.1 s
100x100 matrix inverse: DM: 6.5 s
110x110 matrix inverse: DM: 10.2 s
120x120 matrix inverse: DM: 14.8 s
130x130 matrix inverse: DM: 19.9 s
140x140 matrix inverse: DM: 27.8 s
150x150 matrix inverse: DM: 36.1 s
...
```
Here DomainMatrix inverted a 150x150 matrix in 30 seconds but Matrix could only invert a 17x17 matrix in that time. This is a significant increase in the size of problems that can be attempted. Other DomainMatrix methods are faster for this operation e.g. `inv_den` can invert a 200x200 matrix in the same time using more efficient fraction-free methods.

It is still possible to do much faster than DomainMatrix but it requires writing e.g. C code rather than using pure Python code as DomainMatrix does. The `python_flint` library has C code for doing precisely these things for ZZ, QQ and for matrices of univariate polynomials. For dense matrices of small integers like these examples `python_flint` is about 100x faster than DomainMatrix. The other advantage of having the Matrix routines call into DomainMatrix is that we could optionally delegate some operations to `python_flint` making them much faster still.

What needs to be done is to explore which Matrix methods can be made faster by using DomanMatrix when the domain is ZZ or QQ. In each case there are several considerations:

1. Whether to use DomainMatrix at all.
2. If using DomainMatrix whether to use its sparse or dense representations.
3. Which domain to use (ZZ or QQ).
4. Which exact DomainMatrix methods to use.

I want to add code to methods like Matrix.inv that will selectively choose to use DomainMatrix in situations where it makes sense to do so. I will report many timings in this issue to explore which are the best applications of this for making Matrix methods faster.

In the example of `Matrix.inv()` above the slow part is in the `Matrix.rref` method. Since `rref` is an internal bottleneck for many `Matrix` methods I think that it it makes sense to focus on making that faster before considering anything else. Even just in that case and just for ZZ and QQ there are a number of different DomainMatrix methods that can be used:

1. The dense `rref` method (needs a field so QQ rather than ZZ)
2. The sparse `rref` method (needs a field)
3. The dense `rref_den` method (fraction-free so can be ZZ or QQ)
4. The sparse `rref_den` method (fraction-free)

Probably in most cases it will be fastest to use the sparse `rref_den` method but I will produce timings to explore this with matrices of different sizes, sparseness and bit-counts. There are other considerations as well such as if we start with the QQ domain we could use `QQ` with `rref_den` or we could clear denominators, convert to ZZ and use `rref_den` over the integers. Conversely if we start with ZZ we could convert to QQ and then use `rref`. Again I suspect that clearing denominators and using `rref_den` over `ZZ` is almost always best but I will produce timings to explore this.
