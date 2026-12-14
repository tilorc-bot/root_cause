# 28169: `sympy.discrete.transforms.fft` performs inverse FFT

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28169](https://github.com/sympy/sympy/issues/28169) |
| **State** | open |
| **Labels** | `discrete` |
| **Opened** | 2025-06-19 |
| **Updated** | 2025-06-26 |

## Body

Due to a switched sign in this [line], `sympy.discrete.transforms.fft` produces an unexpected result:
```python
In [1]: import numpy as np

In [2]: import sympy as sy

In [3]: sy.__version__
Out[3]: '1.14.0'

In [4]: x = [0, 1, 0, 0]

In [5]: np.fft.fft(x)
Out[5]: array([ 1.+0.j,  0.-1.j, -1.+0.j,  0.+1.j])

In [6]: sy.fft(x)  # wrong result
Out[6]: [1, I, -1, -I]

In [7]: N = len(x)  # manual computation:
   ...: [sum(c*sy.exp(-sy.I*2*sy.pi*n*k/N) for n, c in enumerate(x)) for k in range(N)]
Out[7]: [1, -I, -1, I]
```


[line]: https://github.com/sympy/sympy/blob/16fa855354eb7bcabd3fe10993841e03b1382692/sympy/discrete/transforms.py#L47

