# 15793: Temporary files in external/tests/test_autowrap.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15793](https://github.com/sympy/sympy/issues/15793) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2019-01-16 |
| **Updated** | 2019-01-23 |

## Body

![image](https://user-images.githubusercontent.com/34944973/51283490-b2f7a200-1a2b-11e9-9fc1-2e8a7159ac87.png)

My previous PR #15354 had dealed with cleanups of `utilities/tests/test_autowrap.py`, but I think the tests in `external/tests/test_autowrap.py` are also having problems for temporary file cleanups in my system.

Those test codes are using implicit directory specification, and I think there are routines inside code generators that are automatically creating temporary directories using `mkdtemp`, with its own cleanup routine, but I don't think they are working properly.

Can anyone check temporary directory in your system by
```
>>>from tempfile import gettempdir
>>>gettempdir()
```
and inspect if the test is generating some files not getting cleaned up?


