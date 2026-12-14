# 22787: Bug in fourier_transform

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22787](https://github.com/sympy/sympy/issues/22787) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2022-01-03 |
| **Updated** | 2022-01-07 |

## Body

both the functions `fourier_transform` and `_fourier_transform` give the (same but) wrong result, when applied to the function `sin(x)**2/x**2`. Here is the sample code:

```python
from sympy.abc import *
from sympy import *
from sympy.integrals.transforms import _fourier_transform, fourier_transform

f = sin(x)**2/x**2
F = _fourier_transform(f, x, k, a=1/(2*pi), b=-1, name='F')
plot(F, (k, -3, 3))
```

![image](https://user-images.githubusercontent.com/95348725/147909830-9a605453-597c-4e03-b4b6-f15ad1142d99.png)

or in formula

![image](https://user-images.githubusercontent.com/95348725/147909854-c3850b65-0719-46b1-80da-9c7f118feb0b.png)

This cannot be true, however. As `f` is real, the Fourier transform must satisfy F*(k) = F(-k). And since the Fourier transform itself is real, it must be even: F(k)=F(-k). Obviously, the result of sympy is not.

Sympy version used: 1.9

