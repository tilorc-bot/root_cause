# 29731: A summation that evaluates to 0 even though it can be nonzero depending on the variable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29731](https://github.com/sympy/sympy/issues/29731) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2026-05-02 |
| **Updated** | 2026-05-04 |

## Body

In the following example, a summation evaluates as 0 even though it can be nonzero depending on the variable:

```
In [1]: def stirling(k, j):
   ...:     # Stirling numbers of the second kind.
   ...:     i=symbols('stirling_i',integer=True)
   ...:     return Sum(binomial(j,i)*(-1)**(j-i)*i**k,(i,0,j))/factorial(j)
   ...: 

# Always zero even though n can be 1
In [2]: stirling(1,n).doit()
Out[2]: 0

# Correct result if 1 is substituted for n
In [3]: stirling(1,n).subs(n,1).doit()
Out[3]: 1
```
