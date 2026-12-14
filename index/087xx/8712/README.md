# 8712: Add flexibility to polar_lift

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8712](https://github.com/sympy/sympy/issues/8712) |
| **State** | open |
| **Labels** | `functions`, `integrals.meijerg` |
| **Opened** | 2014-12-29 |
| **Updated** | 2026-09-05 |

## Body

In the documentation of meijerint there is a [link](http://nessgrh.wordpress.com/2011/07/07/tricky-branch-cuts/) to a post on the problems of computing the inverse Fourier transform of `1/(I*x + 1)`. The principal reason for these problems is that the function is not integrable over the real line (in the sense of Lebesgue). The transform can only be obtained by a limit process, which implies that extra care has to be taken.
The integral to be computed is

```
In [1]: f = exp(I*t*x)/(I*x + 1)
In [2]: I0 = integrate(f, (x, -oo, oo))
```

First, it is split into two parts to be computed separately.

```
In [3]: I1 = integrate(f, (x, 0, oo))
In [4]: I2 = integrate(f, (x, -oo, 0))
```

By manual computation one gets `I1 = -I*exp(-t)*expint(1, -t)` for `t` in the upper halfplane. This agrees with the value computed by the algorithm

```
In [5]: print(I1)
Piecewise((-I*(expint(1, t*exp_polar(I*pi)) + 2*I*pi)*exp(-t), Abs(periodic_argument(exp_polar(-I*pi/2)*polar_lift(t), oo)) <= pi/2), (Integral(exp(I*t*x)/(I*x + 1), (x, 0, oo)), True))
```

as `-t = t*exp_polar(-I*pi)` for `t` in the upper halfplane and

```
In [8]: print(expint(1, t*exp_polar(-I*pi)))
expint(1, t*exp_polar(I*pi)) + 2*I*pi
```

Note that the algorithm already includes the limit values 0 and `pi` of `arg(t)` resulting in the correct inverse Fourier transform of  the part of `1/(I*x + 1)` on the positive real line.

Similarly, `I2 = I*exp(-t)*expint(1, -t)` for `t` in the lower halfplane while the algorithm yields

```
In [9]: print(I2)
Piecewise((I*exp(-t)*expint(1, t*exp_polar(I*pi)), Abs(periodic_argument(exp_polar(I*pi/2)*polar_lift(t), oo)) <= pi/2), (Integral(exp(I*t*x)/(I*x + 1), (x, -oo, 0)), True))
```

Again, the results agree, at least for arguments `t` in the lower halfplane. However, there is a problem with limits in the condition which should say that `arg(t)` lies between `-pi` and 0. At the upper limit, where `t` is real an positive, the condition is satisfied:

```
In [11]: print(periodic_argument(exp_polar(I*pi/2)*polar_lift(1), oo))
pi/2
```

but at the lower limit, where `t` is real and negative, we get the wrong value

```
In [12]: print(periodic_argument(exp_polar(I*pi/2)*polar_lift(-1), oo))
3*pi/2
```

It appears that an enhancement of polar_lift is needed. In this particular case a flag indicating that the argument of a negative real number should be `-pi` instead of `pi` would suffice. However, a more general solution could be giving an interval of expected lifts as an extra argument with the default value  `(-pi, pi]`.

There is still another problem:

```
In [14]: print(simplify(I0))
Piecewise((2*pi*exp(-t), t > 0), (Integral(exp(I*t*x)/(I*x + 1), (x, -oo, oo)), True))
```

The rules for combining conditions omit the case `t < 0` apparently because the intervals `[-pi, 0]` and `[0, pi]` only have 0 in common. This is wrong since the inverse Fourier transform, with real argument `t`, is obtained by taking limits in the complex plane, not on a Riemann surface. Hence the argument values `pi` and `-pi` should be considered as equal. If polar_lift is modified as indicated above, it should be possible to include the case `t < 0` in the result.

