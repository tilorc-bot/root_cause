# 23574: Force sympy to display negative exponents as positive exponents in the denominator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23574](https://github.com/sympy/sympy/issues/23574) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2022-06-03 |
| **Updated** | 2025-03-13 |

## Body

`fps(5/(6-x))` becomes 
![image](https://user-images.githubusercontent.com/10492604/171967349-27c85cf4-fe84-4794-8550-eb94ef003be3.png)
but I would rather choose to have it display the 6**(-k-1) as 1/(6**(k+1)
