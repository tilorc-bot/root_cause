# 4835: Refactor pattern matching and substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4835](https://github.com/sympy/sympy/issues/4835) |
| **State** | open |
| **Labels** | `Bug`, `Matching`, `imported` |
| **Opened** | 2009-12-02 |
| **Updated** | 2015-04-17 |

## Body

```
At the moment, pattern matching and substitution are unreliable and
unpredictable and their code is hard to understand. So it's time to
refactor this!

I've pushed the results of my attempts to github (rlamy's branch
"pattern-wip-091202"). That's a work in progress with no set goal, but I
believe that the first 4 commits are ready to be pushed in, and improve
significantly code readability while solving minor logic issues.
```

Original issue for #4835: http://code.google.com/p/sympy/issues/detail?id=1736
Original author: https://code.google.com/u/101272611947379421629/
Referenced issues: #3997
Original owner: https://code.google.com/u/101272611947379421629/

