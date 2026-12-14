# 20374: Travis CI .com migration and free plans limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20374](https://github.com/sympy/sympy/issues/20374) |
| **State** | open |
| **Labels** | `Travis` |
| **Opened** | 2020-11-02 |
| **Updated** | 2020-12-19 |

## Body

Travis CI is migrating all .org builds to .com by the end of the year (see https://docs.travis-ci.com/user/migrate/open-source-repository-migration#frequently-asked-questions). We are currently using .org. I don't know if we need to do anything for this, or if it will happen automatically.

A more important issue is that Travis is limiting the number of builds per month on their free plan to 10000 minutes per month. See https://blog.travis-ci.com/2020-11-02-travis-ci-new-billing. I don't how many minutes we use per month currently. If we are well under 10000, then we don't need to worry about this. But if we go over, we may want to consider moving part or all of our builds to another CI service. I don't think we will be able to tell how many minutes we use until the .com migration happens, though we can probably estimate it from the current build logs.
