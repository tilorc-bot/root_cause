# 22943: RootOf for polynomials with irrational algebraic coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22943](https://github.com/sympy/sympy/issues/22943) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-01-28 |
| **Updated** | 2024-07-12 |

## Body

The set of algebraic numbers is the set of all numbers that are roots of polynomials having rational coefficients. Since the set of algebraic numbers is algebraically closed it should be possible to represent the roots of any polynomial with algebraic number coefficients as the root of a polynomial with rational coefficients.

Currently rootof (and so also `real_roots`, `all_roots` etc) support: only polynomials with rational coefficients:
```python
In [15]: p = sqrt(2) * x ** 3 + sqrt(3) * x + cbrt(3)

In [16]: rootof(p, 0)
---------------------------------------------------------------------------
NotImplementedError
```

There is a method that can extend this which is described in
```
Computer Algebra: Symbolic and Algebraic Computation
Second Edition
Edited by
B. Buchberger, G. E. Collins, and R. Loos
in cooperation with R. Albrecht
```
The algorithm is described in the chapter "Loos, R.: Computing in Algebraic Extensions" as "Algorithm 3 (NORMAL)" and is something like:

- Input: a polynomial `B*(x)` with coefficients `a_0`, `a_1, ..., a_n` that are algebraic numbers.
- Output: a polynomial `C(x)` with rational coefficients such that every root `B*(x)` is also a root of `C(x)`

1. Find a primitive element `alpha` with minimal polynomial `A` for an extension field that contains all the coefficients `a_i` and also polynomials `B_i` with rational coefficients such that for each `i` we have `a_i = B_i(alpha)`.
2. Compute `D(y) = gcd(A(y), B_n(y))` and if it has positive degree compute `A* = A/D`, now reduce all `B_i` modulo `A*` and set `A = A*`
3. Define `B(y, x) = B_0(y) + B_1(y)*x + ... + B_n(y)*x**n`.
4. Compute `C(x) = resultant(A(y), B(y, x), y)` and return `C(x)`

Here's a demonstration (skipping step 2):
```python
In [36]: p = sqrt(2) * x ** 3 + sqrt(3) * x ** 2 + sqrt(3) * x + cbrt(3)

In [37]: p
Out[37]: 
    3       2          3 ___
√2⋅x  + √3⋅x  + √3⋅x + ╲╱ 3 

In [38]: A, rA, Bs = primitive_element(Poly(p, x).all_coeffs(), y, ex=True)

In [39]: B = sum(Poly(Bi, y).as_expr() * x ** i for i, Bi in enumerate(Bs[::-1]))

In [40]: r = resultant(A, B, y)

In [41]: nroots(p, 3)
Out[41]: [-1.01, -0.107 - 0.999⋅ⅈ, -0.107 + 0.999⋅ⅈ]

In [42]: nroots(r, 3)
Out[42]: 
[-1.01, -1.0, 0.493, 0.638, 1.59, 2.06, -1.04 - 0.545⋅ⅈ, -1.04 + 0.545⋅ⅈ, -1.01 - 0.92⋅ⅈ, -1.01 + 0
.92⋅ⅈ, -0.936 - 0.243⋅ⅈ, -0.936 + 0.243⋅ⅈ, -0.859 - 1.15⋅ⅈ, -0.859 + 1.15⋅ⅈ, -0.735 - 0.441⋅ⅈ, -0.7
35 + 0.441⋅ⅈ, -0.629 - 1.26⋅ⅈ, -0.629 + 1.26⋅ⅈ, -0.417 - 0.566⋅ⅈ, -0.417 + 0.566⋅ⅈ, -0.368 - 1.21⋅ⅈ
, -0.368 + 1.21⋅ⅈ, -0.107 - 0.999⋅ⅈ, -0.107 + 0.999⋅ⅈ, -0.035 - 0.594⋅ⅈ, -0.035 + 0.594⋅ⅈ, 0.182 - 
0.664⋅ⅈ, 0.182 + 0.664⋅ⅈ, 0.355 - 0.458⋅ⅈ, 0.355 + 0.458⋅ⅈ, 0.413 - 0.335⋅ⅈ, 0.413 + 0.335⋅ⅈ, 1.81 
- 0.216⋅ⅈ, 1.81 + 0.216⋅ⅈ, 1.99 - 0.152⋅ⅈ, 1.99 + 0.152⋅ⅈ]

In [43]: p
Out[43]: 
    3       2          3 ___
√2⋅x  + √3⋅x  + √3⋅x + ╲╱ 3 

In [44]: r
Out[44]: 
    36        34         33         32         31         30          29          28          27   
64⋅x   - 576⋅x   - 1152⋅x   + 1584⋅x   + 8640⋅x   + 8640⋅x   - 17280⋅x   - 57780⋅x   - 47520⋅x   + 

       26           25           24          23           22           21           20           19
68364⋅x   + 217080⋅x   + 205389⋅x   - 69012⋅x   - 428166⋅x   - 535572⋅x   - 246645⋅x   + 227448⋅x  

           18           17           16           15          14          13          12          1
 + 542232⋅x   + 548208⋅x   + 354699⋅x   + 153900⋅x   + 40014⋅x   - 10692⋅x   - 28917⋅x   - 22356⋅x 

1          10         9         8         7        6     
  - 12150⋅x   - 9720⋅x  - 7290⋅x  - 2916⋅x  - 486⋅x  + 81
```
I wonder if this should be used automatically by `rootof` or in other situations such as `real_roots` etc: `rootof(p)` could return a `CRootOf` for a rational polynomial. Alternatively it could still represent itself as a polynomial with algebraic coefficients but there could be a way of converting it to a polynomial with rational coefficients. Computing a `primitive_element` can be very slow so I'm not sure if this should be enabled by default or not.
