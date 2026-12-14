# 25349: ask returns True instead of raising inconsistent assumptions exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25349](https://github.com/sympy/sympy/issues/25349) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2023-07-10 |
| **Updated** | 2023-07-17 |

## Body

```
from sympy import ask, Q
from sympy.abc import x, y
ask(Q.positive(x), Q.positive(x) & Q.positive(y) & ~Q.positive(y)) # returns True instead of raising exception
```

The problem happens at lines 471 , 472 (of ask.py):
```
 # extract the relevant facts from assumptions with respect to args
 local_facts = _extract_all_facts(assump_cnf, args)
```
here we lose all of the predicate that don't have x as their argument.

Originally, I had thought this error had originated from satask, but it correctly rasies an exception here:
```
from sympy.assumptions.satask import satask
satask(Q.positive(x), Q.positive(x) & Q.positive(y) & ~Q.positive(y)) # correctly raises inconsistent assumptions exception
```
However, with a little modification satask has the same bug: 
```
satask(Q.positive(x), Q.positive(x) & Q.positive(y) & Q.zero(y)) # returns True instead of raising exception
``` 
The problem is due the `get_all_relevant_facts` function which only thinks facts relating to the variables in the proposition are relevant. Facts about expressions like y which don't appear in the predicate are ignored. 

Edit: here's a modified case where  satask correctly raises the exception:
```
satask(Q.positive(x) & Q.positive(y), Q.positive(x) & Q.positive(y) & Q.zero(y)) # correctly raises exception
```
