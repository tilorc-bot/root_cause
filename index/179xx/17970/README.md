# 17970: How can we subclass categories.Object when python confuses it with object builtin?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17970](https://github.com/sympy/sympy/issues/17970) |
| **State** | open |
| **Labels** | `categories` |
| **Opened** | 2019-11-27 |
| **Updated** | 2019-11-27 |

## Body

![image](https://user-images.githubusercontent.com/1606391/69684703-7d214200-106e-11ea-8f2c-ad37198faee5.png)

In the lower right it shows a lower-case 'object'.  Which means python thinks that the Object type I'm referring to is actually object.  have tried all ways of calling super() __init__.  Same error.
