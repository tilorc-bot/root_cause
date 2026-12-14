# 20340: Large floating point differences in results when using xreplace() and autowrap()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20340](https://github.com/sympy/sympy/issues/20340) |
| **State** | open |
| **Labels** | `physics.mechanics`, `utilities.autowrap` |
| **Opened** | 2020-10-26 |
| **Updated** | 2020-10-31 |

## Body

I have a large matrix of expressions with 800k operations. I've stored it in this file:

[large_matrix.txt](https://github.com/sympy/sympy/files/5437888/large_matrix.txt) [10 Mb]

The matrix is generated in the code in this PR: https://github.com/pydy/pydy/pull/122

If I use `xreplace()` to evaluate this matrix with floating point values I get a result. If I then use `autowrap()` to numerically evaluate the matrix I get a different result. I would expect the results to be similar within values close to machine precision, but they all aren't. I'm getting errors as large as `1e-01` in some entries but others are as expected `1e-14` to `1e-17`. Here are the results from the script below:

```
In [1]: run compare_xreplace_and_autowrap.py
Loading the large matrix.
Xreplacing.
Autowrapping with C
Comparison of autowrapped C and xreplace
[[ 0.00000000e+00 -2.88657986e-15 -2.77555756e-17 -1.06581410e-14
  -1.15463195e-14 -1.38777878e-17]
 [ 2.63929901e-02 -3.21755654e-02  3.18323442e-04 -6.14592598e-02
  -1.27230835e-01 -3.76451545e-04]
 [ 1.21555293e-03 -1.48187464e-03  1.46606728e-05 -2.83056156e-03
  -5.85973070e-03 -1.73378150e-05]
 [-1.38777878e-17  0.00000000e+00 -6.93889390e-18  0.00000000e+00
  -1.42247325e-16 -5.55111512e-17]
 [ 1.90819582e-17  0.00000000e+00 -2.77555756e-17  0.00000000e+00
   1.11022302e-16 -1.38777878e-17]
 [-2.77555756e-17  0.00000000e+00 -1.38777878e-17  2.77555756e-17
   0.00000000e+00  2.77555756e-17]]
Autowrapping with Fortran
Comparison of autowrapped Fortran and xreplace
[[ 0.00000000e+00 -2.88657986e-15 -2.77555756e-17 -1.06581410e-14
  -1.15463195e-14 -1.38777878e-17]
 [ 2.63929901e-02 -3.21755654e-02  3.18323442e-04 -6.14592598e-02
  -1.27230835e-01 -3.76451545e-04]
 [ 1.21555293e-03 -1.48187464e-03  1.46606728e-05 -2.83056156e-03
  -5.85973070e-03 -1.73378150e-05]
 [-1.38777878e-17  0.00000000e+00 -6.93889390e-18  0.00000000e+00
  -1.42247325e-16 -5.55111512e-17]
 [ 1.90819582e-17  0.00000000e+00 -2.77555756e-17  0.00000000e+00
   1.11022302e-16 -1.38777878e-17]
 [-2.77555756e-17  0.00000000e+00 -1.38777878e-17  2.77555756e-17
   0.00000000e+00  2.77555756e-17]]
Comparison of autowrapped Fortran and autowrapping C
[[0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0.]]
```

With other large matrices, for example those from `pydy.models.n_link_pendulum_with_cart` I don't get discrepancies between xreplace and autowrap. I understand that floating point errors can occur and can multiply for specific operations and that could be an explanation. But I don't know exactly what `xreplace()` does and I can't compare it to `evalf()` or `subs()`*. I'd really like to be able to evaluate this expression to a `1e-17` precision with SymPy's arbitrary precision capabilities so that I have the correct answer and then compare the C/Fortran results to see what kind of floating point errors arise.

*Note that `.evalf(subs={})` does not complete in a reasonable amount of time. Neither does `subs()`. I've yet to wait it out. Trying `lambdify()` kills my Python interpreter. I'm not sure Python `lambda` functions can handle such large expressions.

**It is worth nothing that CSE will reduce the number of operations to something like a 1000 but I also get discrepancies between xreplace() and the CSE'd expressions. This is done with PyDy's `CythonMatrixGenerator()` which CSE's the expressions and generates C code. Autowrap doesn't CSE yet.

Questions:

- What does xreplace() do and should I expect it to not generate the same floating point errors as the C and Fortran code?
- Is there any way to evaluate this expression to an arbitrary precision (in a reasonable amount of time)?
- Are there good ways to examine these expressions to find out if there are (sub)expressions that will result in large floating point errors?

Here is the script to reproduce the results:

```python
import sympy as sm
from sympy.utilities.autowrap import autowrap

rf, rr = sm.symbols('rf rr')
d1, d2, d3 = sm.symbols('d1 d2 d3')
l1, l2, l3, l4 = sm.symbols('l1 l2 l3 l4')
g = sm.symbols('g')
mc, md, me, mf = sm.symbols('mc md me mf')
ic11, ic22, ic33, ic31 = sm.symbols('ic11 ic22 ic33 ic31')
id11, id22 = sm.symbols('id11 id22')
ie11, ie22, ie33, ie31 = sm.symbols('ie11 ie22 ie33 ie31')
if11, if22 = sm.symbols('if11 if22')
q1, q2, q3, q4, q5, q6, q7, q8 = sm.symbols('q1, q2, q3, q4, q5, q6, q7, q8')

float_subs = {
    d1: 0.9534570696121849,
    d2: 0.2676445084476887,
    d3: 0.03207142672761929,
    g: 9.81,
    ic11: 7.178169776497895,
    ic22: 11.0,
    ic31: 3.8225535938357873,
    ic33: 4.821830223502103,
    id11: 0.0603,
    id22: 0.12,
    ie11: 0.05841337700152972,
    ie22: 0.06,
    ie31: 0.009119225261946298,
    ie33: 0.007586622998470264,
    if11: 0.1405,
    if22: 0.28,
    l1: 0.4707271515135145,
    l2: -0.47792881146460797,
    l3: -0.00597083392418685,
    l4: -0.3699518200282974,
    mc: 85.0,
    md: 2.0,
    me: 4.0,
    mf: 3.0,
    q1: 0.0,
    q2: -0.17447337661787718,
    q3: 0.0,
    q4: 0.6206670416476966,
    q5: 0.3300446174593725,
    q6: 0.0,
    q7: -0.2311385135743,
    q8: 0.0,
    rf: 0.35,
    rr: 0.3,
}

print('Loading the large matrix.')
with open('large_matrix.txt') as f:
    M = sm.sympify(f.read())

M_from_xreplace = sm.matrix2numpy(M.xreplace(float_subs), dtype=float)

print('Autowrapping with C')
eval_autowrapped_c = autowrap(M,
                              language='C',
                              backend='cython',
                              args=float_subs.keys())
M_from_autowrap_c = eval_autowrapped_c(*float_subs.values())

print('Comparison of autowrapped C and xreplace')
print(M_from_autowrap_c - M_from_xreplace)

print('Autowrapping with Fortran')
eval_autowrapped_fortran = autowrap(M,
                                    language='F95',
                                    backend='f2py',
                                    args=float_subs.keys())
M_from_autowrap_f = eval_autowrapped_fortran(*float_subs.values())

print('Comparison of autowrapped Fortran and xreplace')
print(M_from_autowrap_f - M_from_xreplace)
```
