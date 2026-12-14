# 16244: Symbolic functions in the ntheory module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16244](https://github.com/sympy/sympy/issues/16244) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2019-03-12 |
| **Updated** | 2020-09-09 |

## Body

Many functions in the ntheory module only accept integer arguments. But they could be useful accepting symbolic arguments as well. For instance, many infinite products cannot currently be represented in SymPy because `prime` does not accept symbolic inputs. 

Nominally to fix this for a given function, one just needs to take the function definition turn it into a `Function` subclass, then put the logic in the `eval` classmethod that returns None if the argument isn't an exact integer. But it would also be good to add things like pretty printing, and other symbolic methods or simplifications if possible. 
