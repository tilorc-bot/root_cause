# 16005: len(list) == 0 vs not list (and a bit is_number)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16005](https://github.com/sympy/sympy/issues/16005) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2019-02-16 |
| **Updated** | 2019-02-16 |

## Body

As I learnt that `len(object.free_symbols) == 0` is (more or less) equivalent to `object.is_number`(the difference is the existence of undefined functions if I understood the documentation correctly), I started to grep for places where this could be replaced. They were quite few, but I realized that sometimes `len(list) == 0` is checked as `not list`, which of course is correct. I can also think that it is as clear and if nothing else more compact. 

Is there any opinion on what is the best way to write this for Sympy? For consistency it seems like it would be nice to have it the same (unless there are specific reasons for it). Not sure if there is any difference in run time.

There are 153 instances of `len(` and `== 0` on the same line. Some are not valid, but most are.

There are also some cases of `not object.free_symbols` which then possibly could be replaced to `object.is_number` as this is slightly faster based on the documentation.

