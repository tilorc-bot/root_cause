# 26368: sympy.floor returns wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26368](https://github.com/sympy/sympy/issues/26368) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-18 |
| **Updated** | 2026-03-11 |

## Body

I added this to #13098 as a comment because I think it is related but I'm opening a new issue so that you guys notice; hope it helps:
```
>>> sympy.floor((sympy.log(2**30-1,2)+1))
30
>>> sympy.floor((sympy.log(2**31-1,2)+1))
32
```
This is on both 1.12 and 1.13.dev. 

On 1.12 we have additionally this problem:
```
>>> int((sympy.log(2**359-1,2)+1))
359
>>> int((sympy.log(2**360-1,2)+1))
361
```
which seems to have been fixed on 1.13.dev though (see [this colab](https://colab.research.google.com/drive/1EPDf_GudFRQzJeZhp-jOhxny5Z3_IGrd?usp=sharing)).

_Originally posted in https://github.com/sympy/sympy/issues/13098#issuecomment-1988964152_
            
