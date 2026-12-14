# 16832: Should Sum accept domains like S.Naturals0 as limits?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16832](https://github.com/sympy/sympy/issues/16832) |
| **State** | open |
| **Labels** | `concrete`, `sets` |
| **Opened** | 2019-05-14 |
| **Updated** | 2019-05-23 |

## Body

<!-- The title above should be a short description of the issue. -->

#### Problem
As discussed in https://github.com/sympy/sympy/issues/16806 `Range`  is now being accepted to `Sum`. While working on `stats` module I found that, some `sets` of various distributions can be like, `S.Naturals0` which sum currently cannot process as limits. So, will it be good to pass such objects as limits to `Sum`? Is it intuitive enough?

#### Example of problem
N/A

#### Other comments/references
See [this](https://github.com/sympy/sympy/blob/master/sympy/stats/joint_rv_types.py#L337) for example of how sets can be. We can write those sets as `Range` but this issue is for enhancement of the `Sum` API and is more focused on taking comments rather than directly jumping to code.
If any member of SymPy feels that this is good enough then let's work on it.
