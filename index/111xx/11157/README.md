# 11157: Recursion depth exceeded in modulo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11157](https://github.com/sympy/sympy/issues/11157) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2016-05-24 |
| **Updated** | 2020-02-03 |

## Body

(pi % Sum(pi,(Symbol('a'),1,2)))

causes recursion depth to be exceeded (generated with fuzzer, again).  Possibly uninteresting (modulo may not be supposed to work here) but could point out deeper issues connected to other Sum problem.

[roundloop.zip](https://github.com/sympy/sympy/files/280228/roundloop.zip)

