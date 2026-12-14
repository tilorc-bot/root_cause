# 22425: Zero in SymPy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22425](https://github.com/sympy/sympy/issues/22425) |
| **State** | open |
| **Labels** | `floats`, `matrices` |
| **Opened** | 2021-11-04 |
| **Updated** | 2021-11-16 |

## Body

Sometimes SymPy hesitates to return zero... I've encountered this problem in three applications. There may be a solution to this already, however I haven't seen it yet.

- Problem 1: Real symmetric Matrices have only real eigenvalues...
- Problem 2: Analiticity of Möbius transform
- Problem 3: Problem 3: Stationary Points of  Himmelblau Function

Problem 1:
```python
A = sym.Matrix(([1, 4, -2],
                [4, 0, 0],
                [-2, 0, 3]))
```
should have only real eigenvalues, since it is symmetric, but SymPy returns complex eigenvalues with an imaginary part of the order `10**(-126)`...

Problem 1:

The Moebius transform
```python
f = (7.6*sym.I*(x + sym.I*y) - c*sym.I)/(-d*x - d*sym.I*y + 1)
```
fulfills the Cuchy-Rieman conditions, i.e.
```python
sym.simplify(sym.diff(sym.im(f), y)-sym.diff(sym.re(f), x)) = 0
```
and 
```python
sym.simplify(sym.diff(sym.im(f), x)+sym.diff(sym.re(f), y)) = 0
```
However, when using numerical values for d and c
```python
f = (7.6*sym.I*(x + sym.I*y) - 15.3215831575369*sym.I)/(-2.01599778388644*x - 2.01599778388644*sym.I*y + 1)
```
it does not fullfill the Cauchy-Riemann conidtions anymore

Problem 3:

The Himmelblau function
```python
f = (x**2+y-11)**2+(x+y**2-7)**2
```
has four stationary points in R x R (https://en.wikipedia.org/wiki/Himmelblau%27s_function)

However
```python
system = [sym.diff(f, x),
          sym.diff(f, y),
        ]


solSet = sym.nonlinsolve(system,[x,y])
solSetReal=[]
for i in list(solSet):
    if i[0].is_real and i[1].is_real:
        solSetReal.append(i)
    
solSetReal 
```
returns only one stationary point in R x R.

While the imaginary parts of the other stationary points are actually zero.
```python
sym.im(list(solSet)[1][0]).evalf()
```
gives a value of the order `10**(-125)`...

I attached a Jupyter Notebbok with the three examples

[sympy_zero_complex.zip](https://github.com/sympy/sympy/files/7479376/sympy_zero_complex.zip)

