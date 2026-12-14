# 15376: document (improve) performance of re(foo) for complicated foo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15376](https://github.com/sympy/sympy/issues/15376) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-10-11 |
| **Updated** | 2019-01-30 |

## Body

The docstring for `re` says

> Returns real part of expression. This function performs only
elementary analysis and so it will fail to decompose properly
more complicated expressions. If completely simplified result
is needed then use Basic.as_real_imag() or perform complex
expansion on instance of this function.

But whatever it does, it should preserve the invariant `Eq(re(foo) + I*im(foo), foo)`. It appears not to do so, however:
```python
>>> a
1013/54 - 40*sqrt(669/25 + 1476909/(1250*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3)) + 2*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3))/27 - 10*(-4 + sqrt(1338/25 -
2*(1757521827/125000 + 6561*sqrt(30812995)*I/12500)**(1/3) +
11664/(25*sqrt(669/25 + 1476909/(1250*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3)) + 2*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3))) -
1476909/(1250*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3)))/2 + sqrt(669/25 +
1476909/(1250*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3)) + 2*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3))/2)**2/27 - 40*sqrt(1338/25 -
2*(1757521827/125000 + 6561*sqrt(30812995)*I/12500)**(1/3) +
11664/(25*sqrt(669/25 + 1476909/(1250*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3)) + 2*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3))) -
1476909/(1250*(1757521827/125000 +
6561*sqrt(30812995)*I/12500)**(1/3)))/27
>>> (a- (re(a)+I*im(a))).n()
-0.e-20 + 5.10920567185059*I
```

A simpler failing example would be good to use in the docs.
