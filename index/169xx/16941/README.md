# 16941: Sparse array being cast into dense array

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16941](https://github.com/sympy/sympy/issues/16941) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2019-06-01 |
| **Updated** | 2019-07-04 |

## Body

This is a overview about all cases related to this issue, which can be refered to while I am opening PRs.

Sparse array has a better performance when it comes to a array whose values are mostly zero. However, there are various cases where a sparse array, explicitly or implicitly, is cast to a dense array. This behavior will not only cause a unnecessary cost of memory but also slow down the code. Thus, the purpose of this issue and the PRs associated is to find all the cases and recontruct them so that, hopefully, an improvement of performance can be brought into Array module.

I will list out all cases that I found below. Please fell free to comment on it.
 
