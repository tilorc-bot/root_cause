# 14854: sympy import time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14854](https://github.com/sympy/sympy/issues/14854) |
| **State** | open |
| **Labels** | `Performance` |
| **Opened** | 2018-07-01 |
| **Updated** | 2022-07-17 |

## Body

I just checked out the sympy's import time with Python 3.7's `importtime` and [tuna](https://github.com/nschloe/tuna)
```
python3.7 -X importtime -c "import sympy" 2> out.log
tuna out.log
```
Bottom line: `sympy.polys` take the lion share. Perhaps this could be lazy-loaded or improved in some other way.

![sympy](https://user-images.githubusercontent.com/181628/42135899-34fc5330-7d52-11e8-90ff-9b0cb1a46ed2.png)

(Related issue: #3396.)
