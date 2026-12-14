# 6922: Tests run slower sometimes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6922](https://github.com/sympy/sympy/issues/6922) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2013-05-14 |
| **Updated** | 2021-11-19 |

## Body

```
For some reason, Travis tests keep timing out. It is always just one test run, usually either Python 2.5 or Python 3.3.  The rest run in a reasonable amount of time.  This is annoying because Travis doesn't show a pull request as passing if one of the tests time out. 

I hacked the test runner to print the run time for each file, and it appears that when the runs slow down, they slow down uniformly. See for example https://travis-ci.org/asmeurer/sympy/jobs/7132028 vs. https://travis-ci.org/asmeurer/sympy/jobs/7132029 .   In that branch (slow_travis) I have also manually set a hash seed and random seed where I observed a slow test run in a previous run (see the commit messages). I'm not sure if it is really the cause, though.

One solution would be to split the tests and doctests into separate builds. It would be great to figure out exactly what causes things to slow down, though.
```

Original issue for #6922: http://code.google.com/p/sympy/issues/detail?id=3823
Original author: https://code.google.com/u/asmeurer@gmail.com/

