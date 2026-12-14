# 14122: [Enhancement] assert_raise_message utility in sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14122](https://github.com/sympy/sympy/issues/14122) |
| **State** | open |
| **Labels** | `Enhancement`, `utilities` |
| **Opened** | 2018-02-08 |
| **Updated** | 2018-02-10 |

## Body

Currently when we write test cases in sympy, the errors raising is asserted simply with `raises` which is good.

I think we can also have an enhanced version of it, `assert_raise_message` which (as the name suggests) actually checks that the output error message is exactly the same as expected.
```
Signature: assert_raise_message(exceptions, message, function, *args, **kwargs)
```
