# 18968: [Discussion] Migrating C Parser from clang.cindex to pycparser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18968](https://github.com/sympy/sympy/issues/18968) |
| **State** | open |
| **Labels** | `Enhancement`, `parsing` |
| **Opened** | 2020-03-27 |
| **Updated** | 2020-04-02 |

## Body

Currently, C parser has been implemented using clang python bindings (`clang.cindex`). But, `clang.cindex` is not yet able to parse the **type** of binary operators or unary operators. Due to this, it is not possible to develop C parser further for remaining implementations(Assignment, AddAugmentedAssignment, SubAugmentedAssignment, MulAugmentedAssignment, DivAugmentedAssignment, ModAugmentedAssignment, For, While).

Hence, [pycparser](https://github.com/eliben/pycparser) can be used, which is very well developed in this context, written purely in Python using PLY and can parse any type of binary operator as well as unary operator. Moreover, it is a pip package(easy to install). Clang python binding is currently under development and since clang is versatile and also supports C++, it is much heavier(more than 300 MB) than pycparser(almost 120 KB).

(For GSoC, along with creating a Java parser, I am planning to extend C parser and complete remaining implementations. So, while trying to implement this, I found this issue of clang.)
