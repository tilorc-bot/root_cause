# 14204: Difficulties with limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14204](https://github.com/sympy/sympy/issues/14204) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-02-14 |
| **Updated** | 2021-11-22 |

## Body

```
>>> print(limit_seq(Sum(1/k, (k, n, 2*n)), n))
None
>>> pprint(limit_seq(Sum(1/k, (k, n, 2*n)), n))
None
```
Default (Latex?) printing of `limit_seq(Sum(1/k, (k, n, 2*n)), n)` executes and returns nothing (I think returning nothing is better than returning the original expression)

```
>>> limit_seq(Sum(1/k, (k, 1, 2*n)) - Sum(1/k, (k, 1, n)), n)
log(2)
```

```
>>> a, k = symbols('a, k', positive=True, integer=True)
>>> print(limit_seq(Sum(a**k, (k, 0, n - 1)).doit()/(a**n), n))
None
>>> print(limit_seq(Sum(a**k, (k, 0, n - 1))/(a**n), n))
1/(a - 1)
>>> pprint(limit_seq(Sum(a**k, (k, 0, n - 1)).doit()/(a**n), n))
None
>>> pprint(limit_seq(Sum(a**k, (k, 0, n - 1))/(a**n), n))
  1  
─────
a - 1
```
Default printing of `limit_seq(Sum(a**k, (k, 0, n - 1)).doit()/(a**n), n)` executes and returns nothing
Default printing of `limit_seq(Sum(a**k, (k, 0, n - 1))/(a**n), n)` gives
```
  1  
─────
a - 1
```
`a` can be 1 in the above
```
>>> a, k = symbols('a, k', positive=True, integer=True)
>>> limit_seq(Sum(1/n, (k, 1, n)).doit()/log(n), n)
0
>>> limit_seq(Sum(1/n, (k, 1, n))/log(n), n)
1
>>> limit_seq(Sum(Rational(1,k), (k, 1, n)).doit()/log(n), n)
Traceback (most recent call last):

  File "<ipython-input-70-8de63e34fe96>", line 1, in <module>
    limit_seq(Sum(Rational(1,k), (k, 1, n)).doit()/log(n), n)

  File ".\sympy\core\numbers.py", line 1490, in __new__
    q = Rational(q)

  File ".\sympy\core\numbers.py", line 1485, in __new__
    raise TypeError('invalid input: %s' % p)

TypeError: invalid input: k
```

