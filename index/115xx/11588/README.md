# 11588: Solvers should return the conditions for result. and some solutions are skiped.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11588](https://github.com/sympy/sympy/issues/11588) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-07 |
| **Updated** | 2019-03-13 |

## Body

Hi again, well this little problem, basically when we solve an eq some times are restricted for some parts, but that don't is returned by solve, ex:

```
>>> x=Symbol("x")
>>> y=Symbol("y")
>>> solve(y+x-x*y-1, x)
[1]
```

this its right and bad, lets explain a little:

```
y+x-x*y-1==0
x(1-y)==1-y  /prod 1/(1-y)
x == 1   // while 1-y != 0
```

basically this return `x==1` only is true while `1-y =! 0` or `y != 1`
theoretically from step 2 must calculate solutions with `y != 1` and the others cases.
Well in this case if `y == 1`, then x can be every number (`x*0==0`) and if `y != 1` then `x == 1`

Cya.

