# 13945: Sum of many variable is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13945](https://github.com/sympy/sympy/issues/13945) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2018-01-17 |
| **Updated** | 2019-02-27 |

## Body

Hi dear SymPy people,

I noticed something strange while generating sums of many variables:
 ```python
a = sympy.symbols('a0:100')
%timeit (sum(a))
# >>> 198 µs ± 11.4 µs per loop (mean ± std. dev. of 7 runs, 1 loop each)

b = sympy.symbols('b0:1000')
%timeit (sum(b))
# >>> 1.85 ms ± 356 µs per loop (mean ± std. dev. of 7 runs, 1 loop each)

c = sympy.symbols('c0:3000')
%timeit (sum(c))
# >>> 5min 7s ± 2.57 s per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

sympy version: 1.1.1
Python 3.5.3
IPython 6.2.1

My workaround has been to split my sum into partial sums and then sum them together. Any idea why that might happen ?

Best,

Pierre
