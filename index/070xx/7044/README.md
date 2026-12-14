# 7044: XFAIL should include the expected error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7044](https://github.com/sympy/sympy/issues/7044) |
| **State** | open |
| **Labels** | `Bug`, `Easy to Fix`, `Testing`, `imported` |
| **Opened** | 2013-07-13 |
| **Updated** | 2026-06-17 |

## Body

```
XFAIL should indicate what kind of exception should be expected to fail. To quote Chris from the mailing list:

"Currently, XFAIL works like an unconditional except-clause which we all agree is a bad idea. And it's a bad idea for the XFAIL, too, because if you don't define a variable properly the test will fail but not for the reasons expected. Does anyone know how to modify XFAIL so it either 1) accepts the type of error that it should fail for or 2) only fails for an assertion error? And in either case prints E rather than F in the report so we know that something is wrong with the test?"

I have modified XFAIL to work like @XFAIL([ValueError]) at https://github.com/asmeurer/sympy/tree/xfail , but I didn't fix anything else yet. What needs to be done:

- Change all tests
- Fix the py.test version
- It should automatically include the skip exception
- It should not kill the test runner if it is used incorrectly.
- Document it, or update existing documentation
- It maybe should automatically include AssertionError.  

If anyone decides to do this, it would also be a good opportunity to go through and fix issue 6571 .
```

Original issue for #7044: http://code.google.com/p/sympy/issues/detail?id=3945
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6571
Original owner: https://code.google.com/u/101069955704897915480/

