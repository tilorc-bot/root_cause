# 14566: [Discussion] on the API of BigUnion and BigIntersection

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14566](https://github.com/sympy/sympy/issues/14566) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2018-03-27 |
| **Updated** | 2020-08-25 |

## Body

This is a discussion rather than issue. The purpose of the issue is to discuss on the API of BigUnion and BigIntersection. How will it look like, what all functions it will override. The idea was proposed in #9815 also few discussion with @asmeurer [here](https://groups.google.com/d/msg/sympy/sLT7goRueSM/gKIfdo3mAgAJ) suggested that having it would be feasible, but not sure on the API.

Few things to be worked on:

- I have tried implementing using [IndexSet](https://github.com/sympy/sympy/issues/9815#issuecomment-373950077), but not sure whether it is a good idea.

- What will be coverage of BigUnion, where it will come in handy for use.

- BigUnion of FiniteSets will be same as `union`, but U [2*n, 2*n + 1] could be something as BigUnion(Interval(2*n, 2*n + 1), n, Integers)[is there any another way to represent?]. [Also not sure of doing something similar with Imagesets]

@jksuom 
