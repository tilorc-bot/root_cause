# 14840: Performance issue with matrix inversion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14840](https://github.com/sympy/sympy/issues/14840) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2018-06-27 |
| **Updated** | 2023-07-31 |

## Body

I wanted to use sympy to invert large integer matrices:

```python
a = [[0, 1, ...], ...]  # Some 256 x 256 binary matrix
inv = Matrix(a).inv()
```
But the intermediate results are getting bigger and bigger, filling up the memory, and the program ultimately fails to produce a result.

However, using a [pure python implementation of the Bareiss aglorithm][gist1], I managed to get a result in about 20 seconds using about 50 MB of RAM. This implementation can be used to compute the adjugate, the inverse and the determinant of a square matrix. Interestingly enough, sympy does use the Bareiss algorithm for the determinant but not for the inverse nor the adjugate.

I'm not so familiar with sympy and I'm definitely not an expert in algebra so I might be missing something. Anyway I wrote a [small benchmark][gist2] and here are the results I get (using sympy 1.1.1):

```
Using n=15:
[Bareiss, Determinant]    >>> 0.002 seconds
[Bareiss, Adjugate]       >>> 0.002 seconds
[Bareiss, Inverse]        >>> 0.002 seconds
[Sympy, Determinant]      >>> 0.028 seconds
[Sympy, Adjugate]         >>> 8.364 seconds
[Sympy, Inverse]          >>> 0.027 seconds

Using n=25:
[Bareiss, Determinant]    >>> 0.009 seconds
[Bareiss, Adjugate]       >>> 0.009 seconds
[Bareiss, Inverse]        >>> 0.011 seconds
[Sympy, Determinant]      >>> 0.122 seconds
[Sympy, Inverse]          >>> 3.635 seconds

Using n=50:
[Bareiss, Determinant]    >>> 0.084 seconds
[Bareiss, Adjugate]       >>> 0.085 seconds
[Bareiss, Inverse]        >>> 0.090 seconds
[Sympy, Determinant]      >>> 1.022 seconds

Using n=100:
[Bareiss, Determinant]    >>> 0.731 seconds
[Bareiss, Adjugate]       >>> 0.736 seconds
[Bareiss, Inverse]        >>> 0.759 seconds
[Sympy, Determinant]      >>> 10.388 seconds

Using n=256:
[Bareiss, Determinant]    >>> 19.633 seconds
[Bareiss, Adjugate]       >>> 19.222 seconds
[Bareiss, Inverse]        >>> 20.007 seconds
```

[gist1]: https://gist.github.com/vxgmichel/080e9999a1020711f27cd60b5c2d14de
[gist2]: https://gist.github.com/vxgmichel/a31b5a13b64899c32c12efaf217415b0
