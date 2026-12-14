# 20709: Equations of (a+sqrt(b))**x + (a-sqrt(b))**x - c form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20709](https://github.com/sympy/sympy/issues/20709) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solveset` |
| **Opened** | 2021-01-01 |
| **Updated** | 2021-02-19 |

## Body

sympy cannot solve the equations 
`solveset(sqrt(2 + sqrt(3)) ** x + sqrt(2 - sqrt(3)) ** x - 4, x)`
`solveset(sqrt(5 + 2*sqrt(6)) ** x + sqrt(5 - 2*sqrt(6)) ** x - 10, x)`

https://math.stackexchange.com/questions/202078/solve-sqrt52-sqrt6x-sqrt5-2-sqrt6x-10
https://math.stackexchange.com/questions/202997/find-the-solution-of-this-equation-sqrt2-sqrt-3x-sqrt2-sqrt-3x-4
I'd note that the answers given by people is not complete over the complex plane and should be extended like
![image](https://user-images.githubusercontent.com/34944973/103445757-99ed6780-4cbb-11eb-94af-ef8761b85a7b.png)
