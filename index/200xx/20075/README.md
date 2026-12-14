# 20075: .evalf(#) drops trailing zeroes even if the digits are requested.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20075](https://github.com/sympy/sympy/issues/20075) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2020-09-12 |
| **Updated** | 2020-09-13 |

## Body

.evalf(number of digits) drops trailing zeros even when the user requests the digits. As a scientist where I sometimes use this to display significant digits, I consider this to be the wrong behavior. 

In the example below only the **1st and last results are what I consider correct**. I think this is a bug.
```
# evalf simple test
var('a')
test = a*3.72001
print(test.evalf(3))
print(test.evalf(4))
print(test.evalf(5))
print(test.evalf(6))
```
returns:
```
3.72*a
3.72*a
3.72*a
3.72001*a
```
