# 23970: Value of the spherical bessel function `jn(0, x)` for negative x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23970](https://github.com/sympy/sympy/issues/23970) |
| **State** | open |
| **Labels** | `core.evalf`, `functions`, `plotting`, `utilities.lambdify` |
| **Opened** | 2022-08-25 |
| **Updated** | 2022-08-27 |

## Body

Plotting the spherical bessel function `plot(jn(0, x))` gives
![j0](https://user-images.githubusercontent.com/1159732/186693223-8335ccfe-afae-4b89-b58f-b499c2ae15f2.png)
However `expand_func` gives:
```python
In [68]: expand_func(jn(0, x))
Out[68]: 
sin(x)
──────
  x 
```
That plots as
![sinc](https://user-images.githubusercontent.coFigure_1m/1159732/186693490-9acf7996-6e8e-4b45-9053-63359f1e1a1e.png)

I'm not sure what the value of `jn(0, x)` for negative `x` should be. It seems that for all complex numbers except those on the imaginary axis `jn(0, x) - sin(x)/x` is equal to zero when evaluated by evalf:
```python
In [1]: (jn(0, x) - sin(x)/x).subs(x, -S(3)/4).n()
Out[1]: -1.81770336006222

In [2]: (jn(0, x) - sin(x)/x).subs(x, -S(3)/4 + I).n()
Out[2]: -0.e-124 - 0.e-125⋅ⅈ

In [3]: (jn(0, x) - sin(x)/x).subs(x, -S(3)/4 - I).n()
Out[3]: -0.e-124 + 0.e-125⋅ⅈ

In [4]: (jn(0, x) - sin(x)/x).subs(x, +S(3)/4 - I).n()
Out[4]: 0.e-125 + 0.e-125⋅ⅈ
```

Plotting the function directly with scipy gives
```python
In [4]: (jn(0, x) - sin(x)/x).subs(x, +S(3)/4 - I).n()
Out[4]: 0.e-125 + 0.e-125⋅ⅈ

In [13]: from scipy.special import spherical_jn

In [14]: from pylab import plot

In [15]: x = np.linspace(-10, 10, 1000)

In [16]: plot(x, spherical_jn(0, x))
Out[16]: [<matplotlib.lines.Line2D at 0x7fddec011ee0>]
```
![scipy](https://user-images.githubusercontent.com/1159732/186695375-61abd53f-c317-4f2d-ac0f-ba72ab734bb9.png)

It seems that `evalf`, `lambdify` and `scipy` are all giving different results for `jn(0, x)`.
