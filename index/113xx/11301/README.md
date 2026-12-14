# 11301: Sum does not seem to simplify before using subs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11301](https://github.com/sympy/sympy/issues/11301) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2016-06-26 |
| **Updated** | 2019-03-15 |

## Body

I have an expression of the form

```
fun = Sum(x**(k + 4)/(k*x), (k, 0, oo))
```

and, when I try to substitute x for 0 I get

```
Sum(0**(k + 4)*zoo/k, (k, 0, oo))
```

I try using simplify before

```
simplify(fun).subs(x, 0)
```

I obtain the same

```
Sum(0**(k + 4)*zoo/k, (k, 0, oo))
```

But If I use expand

```
expand(fun).subs(x, 0)
```

I get

```
Sum(0, (k, 0, oo))
```

I just checked with the ratio of two polynomials

```
 (x**2/x).subs(x, 0)
```

and it returns 0. Is this a bug or is the expected behavior for summations?

