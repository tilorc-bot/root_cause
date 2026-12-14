# 8924: totient(10/5.0) returns ValueError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8924](https://github.com/sympy/sympy/issues/8924) |
| **State** | open |
| **Labels** | `floats`, `functions` |
| **Opened** | 2015-01-31 |
| **Updated** | 2019-03-22 |

## Body

It's by design that totient(real_value) raises ValueError, but in this case shouldn't the answer be returned as 1.  
we can check whether the value is real and positive, if yes then we can check whether it's an integer or not. 
Please correct me if I am wrong.

