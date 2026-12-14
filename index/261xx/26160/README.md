# 26160: TransferFunction order reduction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26160](https://github.com/sympy/sympy/issues/26160) |
| **State** | open |
| **Labels** | `physics.control` |
| **Opened** | 2024-02-02 |
| **Updated** | 2025-03-09 |

## Body

Here is a simple feedback system I was working with:

```python
import sympy as sm
import sympy.physics.control as cn

Ib, Is, c, m, h, g, l2, l1 = sm.symbols('I_b, I_s, c, m, h, g, l2, l1',
                                        real=True, nonnegative=True)
KD, KP, v = sm.symbols('K_D, K_P, v', real=True)
s = sm.symbols('s')

tau1_sq = (Ib + m*h**2)/m/g/h
tau2 = l2/v
tau3 = v/(l1 + l2)
K = v**2/g/(l1 + l2)

Gtheta = cn.TransferFunction(-K*(tau2*s + 1), tau1_sq*s**2 - 1, s)
Gdelta = cn.TransferFunction(1, Is*s**2 + c*s, s)
Dcont = cn.TransferFunction(KD*s, 1, s)

Ginner = cn.Feedback(Dcont*Gdelta, Gtheta)
```

The numerator and denominator polynomials take this form:

```
In [38]: sm.pprint(Ginner.doit().expand().num.collect(s))
 5 ⎛                                                  2                    2       ⎞    4 ⎛                                               2                   2       ⎞    3 ⎛          2   
s ⋅⎝I_b⋅Iₛ⋅K_D⋅g⋅l₁⋅v + I_b⋅Iₛ⋅K_D⋅g⋅l₂⋅v + Iₛ⋅K_D⋅g⋅h ⋅l₁⋅m⋅v + Iₛ⋅K_D⋅g⋅h ⋅l₂⋅m⋅v⎠ + s ⋅⎝I_b⋅K_D⋅c⋅g⋅l₁⋅v + I_b⋅K_D⋅c⋅g⋅l₂⋅v + K_D⋅c⋅g⋅h ⋅l₁⋅m⋅v + K_D⋅c⋅g⋅h ⋅l₂⋅m⋅v⎠ + s ⋅⎝- Iₛ⋅K_D⋅g ⋅h⋅

                 2         ⎞    2 ⎛         2                   2         ⎞
l₁⋅m⋅v - Iₛ⋅K_D⋅g ⋅h⋅l₂⋅m⋅v⎠ + s ⋅⎝- K_D⋅c⋅g ⋅h⋅l₁⋅m⋅v - K_D⋅c⋅g ⋅h⋅l₂⋅m⋅v⎠

In [39]: sm.pprint(Ginner.doit().expand().den.collect(s))
 6 ⎛      2                2            2    2            2    2       ⎞    5 ⎛                                                  2                    2       ⎞    4 ⎛     2               2
s ⋅⎝I_b⋅Iₛ ⋅g⋅l₁⋅v + I_b⋅Iₛ ⋅g⋅l₂⋅v + Iₛ ⋅g⋅h ⋅l₁⋅m⋅v + Iₛ ⋅g⋅h ⋅l₂⋅m⋅v⎠ + s ⋅⎝2⋅I_b⋅Iₛ⋅c⋅g⋅l₁⋅v + 2⋅I_b⋅Iₛ⋅c⋅g⋅l₂⋅v + 2⋅Iₛ⋅c⋅g⋅h ⋅l₁⋅m⋅v + 2⋅Iₛ⋅c⋅g⋅h ⋅l₂⋅m⋅v⎠ + s ⋅⎝I_b⋅c ⋅g⋅l₁⋅v + I_b⋅c 

            2  2              2  2                             2    2    2           2    2       ⎞    3 ⎛                3           2                    2                            2⎞  
⋅g⋅l₂⋅v - Iₛ ⋅g ⋅h⋅l₁⋅m⋅v - Iₛ ⋅g ⋅h⋅l₂⋅m⋅v - Iₛ⋅K_D⋅g⋅h⋅l₂⋅m⋅v  + c ⋅g⋅h ⋅l₁⋅m⋅v + c ⋅g⋅h ⋅l₂⋅m⋅v⎠ + s ⋅⎝- Iₛ⋅K_D⋅g⋅h⋅m⋅v  - 2⋅Iₛ⋅c⋅g ⋅h⋅l₁⋅m⋅v - 2⋅Iₛ⋅c⋅g ⋅h⋅l₂⋅m⋅v - K_D⋅c⋅g⋅h⋅l₂⋅m⋅v ⎠ +

  2 ⎛               3    2  2             2  2         ⎞
 s ⋅⎝- K_D⋅c⋅g⋅h⋅m⋅v  - c ⋅g ⋅h⋅l₁⋅m⋅v - c ⋅g ⋅h⋅l₂⋅m⋅v⎠
```

It would likely be preferable for both the numerator and denominator to be automatically divided by `s**2` to reduce the order of the polynomials to 3 (numerator) and 4 (denominator). Or there should be a method that does this.

The generic application of simplify gives the desired effect, but this may not always do so (not sure) and there is a very specific operation to reduce the order that is likely more efficient.

Here is the result with simplify:

```
In [45]: sm.pprint(Ginner.doit().simplify().expand().num.collect(s))
                               2 ⎛                                2             2     ⎞
K_D⋅g⋅h⋅l₁⋅m + K_D⋅g⋅h⋅l₂⋅m + s ⋅⎝-I_b⋅K_D⋅l₁ - I_b⋅K_D⋅l₂ - K_D⋅h ⋅l₁⋅m - K_D⋅h ⋅l₂⋅m⎠

In [46]: sm.pprint(Ginner.doit().simplify().expand().den.collect(s))
         2                              3 ⎛                             2            2     ⎞    2 ⎛                          2           2     ⎞                                            
K_D⋅h⋅m⋅v  + c⋅g⋅h⋅l₁⋅m + c⋅g⋅h⋅l₂⋅m + s ⋅⎝-I_b⋅Iₛ⋅l₁ - I_b⋅Iₛ⋅l₂ - Iₛ⋅h ⋅l₁⋅m - Iₛ⋅h ⋅l₂⋅m⎠ + s ⋅⎝-I_b⋅c⋅l₁ - I_b⋅c⋅l₂ - c⋅h ⋅l₁⋅m - c⋅h ⋅l₂⋅m⎠ + s⋅(Iₛ⋅g⋅h⋅l₁⋅m + Iₛ⋅g⋅h⋅l₂⋅m + K_D⋅h⋅l₂⋅m

   
⋅v)
```
