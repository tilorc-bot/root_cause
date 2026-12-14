# 21039: Wrong result with `print(floor((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2)))))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21039](https://github.com/sympy/sympy/issues/21039) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2021-03-05 |
| **Updated** | 2021-03-15 |

## Body

Code:

```python
import sympy
import sys
from sympy import floor, sqrt
print(sys.version)
print(sympy.__version__)
print(floor((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2))).simplify()))
print(int((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2))).simplify()))
print(int((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2)))))
print(((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2)))).n())
print(((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2)))).evalf(100))
print(floor((sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2)))))
```

Output:

```
3.9.2 (default, Feb 20 2021, 18:40:11) 
[GCC 10.2.0]
1.7.1
1401
1401
1401
1401.95502034590
1401.955020345904723975480407095776828061872303254213405100639865470667439821359906139170413293151507
1402
```

The last one is wrong.

------

More debugging:

```
re_im
-1402 + re(sqrt(2)/(541131238821888000 - 382637568482834149*sqrt(2)))

re_im.n()
-0.0449796540952760

evalf(re_im, 10, {})
((0, mpz(291), -7, 9), None, 11, None)

to_str(evalf(re_im, 10, {})[0], 20)
'2.2734375'

complex_accuracy(evalf(re_im, 10, {})[0])
9
```

The issue is with the incorrect accuracy value returned by `evalf`.
