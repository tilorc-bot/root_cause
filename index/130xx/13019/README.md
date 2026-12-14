# 13019: solveset should have it's own function like solve's checksol()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13019](https://github.com/sympy/sympy/issues/13019) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2017-07-21 |
| **Updated** | 2019-03-05 |

## Body

I don't know whether it would be a great idea, but while I was working in `solveset`, I thought it should have it's own function similar to `checksol()` in `solve`. At present `solveset` uses `solve's checksol()` to determine whether a `value` is a solution of a function or not.
The idea is on the basis that sooner or later `solveset` has to replace `solve` internally or externally as mentioned in the [docs](http://docs.sympy.org/latest/modules/solvers/solvers.html). 
Since this function turns out to be a useful one, and it has been used a number of times in the module so why not create it for `solveset` to make it fully independent.
It would be great if I get suggestions so that I could know if it is a nicer approach, and also can start implementing sooner.

ping @asmeurer @smichr @aktech @jksuom @kshitij10496 @Shekharrajak 
