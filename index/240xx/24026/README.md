# 24026: Need help with class inheritance, which does not seem to work with "Max" class

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24026](https://github.com/sympy/sympy/issues/24026) |
| **State** | open |
| **Labels** | `Bug`, `functions` |
| **Opened** | 2022-09-07 |
| **Updated** | 2024-02-10 |

## Body

Minimum code example:
```
import sympy

class Max(sympy.Max):
    pass

class Min(sympy.Min):
    pass

print(Max(3, 4), sympy.Max(3, 4))  #--> 3 4
print(Min(3, 4), sympy.Min(3, 4))    #--> 3 3
```

Background: I want to generate TensorFlow graphs and want to extend every sympy class like above. 

Max is not working, it finds the minimum. Am I missing something?
Most classes seem to work, except for the 'Max' class, and i am not sure if other classes might not work aswell.
