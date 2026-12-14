# 23179: Add note about review procedure (no pinging on opening PR!)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23179](https://github.com/sympy/sympy/issues/23179) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2022-02-27 |
| **Updated** | 2022-02-28 |

## Body

Right now, there is quite a lot of (seemingly arbitrary) pinging about reviews. I think that we should add some note about this in the PR template.

This is for example what matplotlib writes (as part of the additional text the first time a PR is opened).

```
            If you have not heard from us in a while, please feel free to ping
            `@matplotlib/developers` or anyone who has commented on the PR.
            Most of our reviewers are volunteers and sometimes things fall
            through the cracks.
```

To me it is a bit annoying to get pings on subjects that I have no idea about. I also think that it may be that other potential reviewers do not review if it was asked for specific names. Finally, while this may increase the number of notifications, it is still better that all developers do get it (and that there is not review pinging on opening the PR).
