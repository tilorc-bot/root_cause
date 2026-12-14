# 11030: doit method of symbolic sum slowed since 0.7.2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11030](https://github.com/sympy/sympy/issues/11030) |
| **State** | open |
| **Labels** | `Performance`, `concrete` |
| **Opened** | 2016-04-19 |
| **Updated** | 2016-04-19 |

## Body

Hi all, I am new to gitter but I have been using sympy for several years for algebraic manipulation as part of a project. I started with sympy-0.7.2 and never really updated until recently (to version 1.0). However, I have found dramatic differences in speed when using the doit method of symbolic sums. Of course I can see that this method has been modified but I am having a hard time figuring out in which way and what is causing it to be so much slower in my case (~10 times). I suspect it has gotten smarter and that it is trying to do more than it used to. I have an extracted a simplified example which takes of the order 0.1 seconds with 0.7.2 and 16 seconds with version 1.0 (http://lpsc.in2p3.fr/lyonnet/shared/test_doit.py). I would really appreciate any help to understand what's going on and how to get similar performance with the latest versions of sympy.

