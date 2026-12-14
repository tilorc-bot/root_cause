# 19595: Integral Output Timed out

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19595](https://github.com/sympy/sympy/issues/19595) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-06-19 |
| **Updated** | 2020-06-21 |

## Body

**`integrate(exp(x*((x**3)-(x-2))/((x**2) + 2)**2), x).doit()`**

I tried performing the above code, on both SymPy 1.5 and Master and it showed
 **`Error: Operation timed out.`**
Would like to work on the same as well.  
