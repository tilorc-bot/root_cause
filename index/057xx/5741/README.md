# 5741: Complicated multiple integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5741](https://github.com/sympy/sympy/issues/5741) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-08-18 |
| **Updated** | 2021-11-19 |

## Body

```
Compare issue 5178 .

We would like to do integrate(sin(x*y*z), (x, 0, pi), (y, 0, pi), (z, 0, pi)). In gsoc-3, the followin sequence of steps can be used to evalute this: http://pastebin.com/raw.php?i=c5EUFijf Can someone verify the result (equations 12 and 13)?

Details:

equation (2) is the part integrate can do on its own

equation (4) is because of issue 5740 equation (5) is because we need some expansion, otherwise meijerint does not now how to integrate this. Presumably risch should be able to do without. polar=True has the same effect as force=True here.

equation (10) computes the lower limit. We have to get rid of the piecewise because it upsets gruntz (for reasons I have not investigated), we also have to manually remove the hyper since series expansions are not implemented (I actually made a misstake here since hyper(0) == 1, but it does not matter for the limit).

I don't know if the integral can be expressed in terms of simpler functions.
```

Original issue for #5741: http://code.google.com/p/sympy/issues/detail?id=2642
Original author: https://code.google.com/u/104531927090589914088/
Referenced issues: #5178, #5740
Original owner: https://code.google.com/u/104531927090589914088/

