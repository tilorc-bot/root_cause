# 19744: AlgebraicElement.from_sympy from AlgebraicNumber is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19744](https://github.com/sympy/sympy/issues/19744) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-07-11 |
| **Updated** | 2020-07-11 |

## Body

I have discovered some impractical slowdowns for prime `n` while I experimented with primitive roots of unity.

```python3
from sympy import *
import itertools
from timeit import timeit

for n in range(2, 17):
    w = AlgebraicNumber(exp(I*2*pi/n))
    domain = QQ.algebraic_field(w)
    print('n = {}'.format(n))
    %time domain.from_sympy(w)
```
```
n = 2
Wall time: 997 µs
n = 3
Wall time: 24.9 ms
n = 4
Wall time: 12 ms
n = 5
Wall time: 110 ms
n = 6
Wall time: 24.9 ms
n = 7
Wall time: 568 ms
n = 8
Wall time: 93 ms
n = 9
Wall time: 484 ms
n = 10
Wall time: 102 ms
n = 11
Wall time: 8.58 s
n = 12
Wall time: 91.1 ms
n = 13
Wall time: 22.7 s
n = 14
Wall time: 594 ms
n = 15
Wall time: 2.82 s
n = 16
Wall time: 1.92 s
```

I see it already works well with bare sympy root, so there should be something in `AlgebraicNumber` mangles with this slowdown.

```python3
from sympy import *
import itertools
from timeit import timeit

for n in range(2, 20):
    w = exp(I*2*pi/n)
    domain = QQ.algebraic_field(w)
    print('n = {}'.format(n))
    %time domain.from_sympy(w)
```
```
n = 2
Wall time: 0 ns
n = 3
Wall time: 6.97 ms
n = 4
Wall time: 1.98 ms
n = 5
Wall time: 9.95 ms
n = 6
Wall time: 993 µs
n = 7
Wall time: 14 ms
n = 8
Wall time: 1.03 ms
n = 9
Wall time: 11 ms
n = 10
Wall time: 9.01 ms
n = 11
Wall time: 21.9 ms
n = 12
Wall time: 1.99 ms
n = 13
Wall time: 22.9 ms
n = 14
Wall time: 15 ms
n = 15
Wall time: 25 ms
n = 16
Wall time: 998 µs
n = 17
Wall time: 29.9 ms
n = 18
Wall time: 2 ms
n = 19
Wall time: 37 ms
```
