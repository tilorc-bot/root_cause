# 10590: untangle core files

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10590](https://github.com/sympy/sympy/issues/10590) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2016-02-14 |
| **Updated** | 2020-04-06 |

## Body

As you can see from the import visualisation https://github.com/rwst/sympy-coredep/blob/master/inside-circle.svg, `sympy/core` files import themselves mutually in several cases (note the parallel double lines). Of course these are not real circular dependencies between two functions but between two files. Nevertheless it would help a lot if the design would be more hierarchical (tree instead of graph).

This metaticket aims to track refactoring efforts to untangle the core files. This is the list of mutual file imports:
- [ ] compatibility <--> sympify
- [ ] symbol <--> sympify
- [ ] basic <--> containers
- [ ] exprtools <--> add
- [ ] exprtools <--> expr
- [ ] mul <--> add
- [ ] mul <--> expr
- [ ] evalf <--> expr
- [ ] symbol <--> function
- [ ] symbol <--> expr
- [ ] symbol <--> basic
- [ ] power <--> mul
- [ ] power <--> numbers
- [ ] power <--> function
- [ ] power <--> expr
- [ ] basic <--> function
- [ ] basic <--> compatibility
- [ ] operations <--> functions
- [ ] add <--> numbers
- [ ] add <--> expr
- [ ] expr <--> numbers
- [ ] expr <--> function

It's not as horrible as it looks. For example, `numbers.py` imports `add.py` and `mul.py` for these lines:

```
from .mul import Mul
Mul.identity = One()
from .add import Add
Add.identity = Zero()
```

which are probably better defined in the resp. files. The many imports at the end also indicate there are circular dependencies that couldn't be resolved otherwise.

