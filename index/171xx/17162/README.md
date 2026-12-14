# 17162: Problem with solve in handling some trigonometric equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17162](https://github.com/sympy/sympy/issues/17162) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-07-07 |
| **Updated** | 2019-07-13 |

## Body

Recently, while using `solve()` to get the solution of some equations, I faced some problems with `solve`. I am not sure whether these are proper issues but I am not getting the desired result.

```
>>> solve(a*sin(x) - b*cos(x), x)
[-2*atan((a - sqrt(a**2 + b**2))/b), -2*atan((a + sqrt(a**2 + b**2))/b)]
```
I think this should simply return `atan(b/a)`. Is there a way I could convert the answer in this form?

**Another problem**:
```
>>> solve(tan(x) - x, x)
File "C:\Python35\lib\site-packages\sympy\solvers\solvers.py", line 1162, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "C:\Python35\lib\site-packages\sympy\solvers\solvers.py", line 1735, in _solve
    raise NotImplementedError('\n'.join([msg, not_impl_msg % f]))
NotImplementedError: multiple generators [x, tan(x)]
No algorithms are implemented to solve equation -x + tan(x)
```
Should it be giving an approximate solution like wolfram does [here](https://www.wolframalpha.com/input/?i=solve(tan(x)-+x))?
