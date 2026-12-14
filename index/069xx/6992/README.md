# 6992: MutableMatrix should be more consistant about in place operations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6992](https://github.com/sympy/sympy/issues/6992) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2013-06-16 |
| **Updated** | 2022-12-21 |

## Body

Some operations on MutableMatrix act in place, and some don't, and it's very confusing.  For example, row_del acts in place, but row_insert doesn't!  There are a bunch of other methods that randomly do or don't act in place with no rhyme or reason.

![image](https://user-images.githubusercontent.com/90703/208708820-bc414d66-4175-4cb5-be53-93bac6191439.png)

Original issue for #6992: http://code.google.com/p/sympy/issues/detail?id=3893
Original author: https://code.google.com/u/asmeurer@gmail.com/

