# 16289: Inconsistent return types from solve for unspecified unknowns and unique solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16289](https://github.com/sympy/sympy/issues/16289) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-03-17 |
| **Updated** | 2019-03-17 |

## Body

I'm working on a patch for solve (using connected components). I'm finding though that I can't reproduce the return type of solve in all cases. These two examples show the inconsistency:
```
In [1]: solve([y, x-3])                                                                                                                                       
Out[1]: {x: 3, y: 0}

In [2]: solve([y, exp(x)+x])                                                                                                                                  
Out[2]: [{x: -LambertW(1), y: 0}]
```
When there are two or more unknowns and solve has to guess what they are the solution naturally comes back as a dict. When the solution is non-unique it is always a list of dicts. In the unique solution case we sometimes get a dict and sometimes a list with one dict.

Is there a rule for this that I'm not understanding or is it just inconsistent?

Which of these two is correct?

My preference is to return a list of dicts always. However that breaks more tests than going the other way and always returning just a dict.
