# 17182: [Enhancement] Missing Nodes from Codegen AST

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17182](https://github.com/sympy/sympy/issues/17182) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2019-07-13 |
| **Updated** | 2019-07-13 |

## Body

There are some nodes that are not available in the codegen module which can be useful for conversion to python and maybe for other languages too.

 ### Binary Operation  
I tested it for the Assignment module and all the operations had to be entered manually, it does not support the python AST BinOp nodes

### Codeblock
The codeblock still only supports Assignments which can be improved further.

### String Type
There is no type node for python string type The String node available is for declaring strings and doesn't represent its type. `Type().from_expr('<any string>')` also raises `ValueError`

### Classes
There are no Nodes to represent any type of classes and any related nodes.

I am still testing the module as I work on the parser and will report if I find anything else.
