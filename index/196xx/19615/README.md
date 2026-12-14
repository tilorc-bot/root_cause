# 19615: evalf() returns symbolic expression or sum of complex conjugates

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19615](https://github.com/sympy/sympy/issues/19615) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2020-06-22 |
| **Updated** | 2020-06-24 |

## Body

```
M=sqrt(Matrix([
 [ 1, 1],
 [-1, 1]]))
print (M.evalf())
```
`sqrt` is not evaluated symbolically and neither `evalf()` is transforming it to numbers.

Compared to:
```
M=Matrix([
 [ 1, 1],
 [-1, 1]])**(1./2)
print (M.evalf())
```
Output here contains `(1 - I)**0.5/2 + (1 + I)**0.5/2`. That should be automatically simplified as it is possible: `= sqrt(sqrt(2))*cos(pi/8) = sqrt(sqrt(2))*sqrt(sqrt(2)/4 + 1/2)`

So according to examples there are three not related bugs by themselves:
1) sqrt on Matrix doesn't count symbolic result, but **(1./2) does it
1) evalf() doesn't transform symbolic expressions into numbers in some cases
2) evalf() is providing sum of complex conjugates that is easy to simplify in many cases into real number, but it shows more complicated complex result
