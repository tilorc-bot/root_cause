# 9534: Integration with spherical harmonics needs help

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9534](https://github.com/sympy/sympy/issues/9534) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-06-16 |
| **Updated** | 2019-03-21 |

## Body

When performing integration with spherical harmonics, such as checking for their normalization, there doesn't seem to be any function expansion. It might be understandable that this isn't done, but the time difference is quite large

Without expansion:

```
[eric@osmium]$ time ./spherical_harmonics.py
  0   0 2*pi*Ynm(0, 0, 0, 2*pi)**2 + 2*pi*Ynm(0, 0, pi, 2*pi)**2
  1  -1 Integral(exp(-2*I*phi)*Integral(sin(theta)*Ynm(1, 1, theta, phi)**2, (theta, 0, pi)), (phi, 0, 2*pi))
  1   0 Integral(sin(theta)*Ynm(1, 0, theta, phi)**2, (theta, 0, pi), (phi, 0, 2*pi))
  1   1 Integral(exp(-2*I*phi)*Integral(sin(theta)*Ynm(1, 1, theta, phi)**2, (theta, 0, pi)), (phi, 0, 2*pi))
./spherical_harmonics.py  69.47s user 0.02s system 99% cpu 1:09.51 total
```

With expansion (`Ynm.expand(func=True)`):

```
[eric@osmium]$ time ./spherical_harmonics.py
  0   0 1
  1  -1 1
  1   0 1
  1   1 1
./spherical_harmonics.py  0.58s user 0.03s system 99% cpu 0.619 total
```

The code is located at https://gist.github.com/68aa3bef4f5ca0cac111.

