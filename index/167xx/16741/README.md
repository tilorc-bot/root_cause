# 16741: Absence of seed for testing of sample in sympy.stats.rv

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16741](https://github.com/sympy/sympy/issues/16741) |
| **State** | open |
| **Labels** | `Testing`, `stats` |
| **Opened** | 2019-04-27 |
| **Updated** | 2019-04-28 |

## Body

#### References
1. https://travis-ci.org/sympy/sympy/jobs/517841957
2. https://github.com/sympy/sympy/pull/16571

#### Brief Description
The above job is failing because the current tests pass wrong parameters to the `LogNormal` distribution as shown below,
```
# Test sampling: Only e^mean in sample std of 0
    for i in range(3):
        X = LogNormal('x', i, 0)
        assert S(sample(X)) == N(exp(i))

```
The standard deviation of zero allows same random number to be generated which is required for testing. However, according to [Wikipedia page](https://en.wikipedia.org/wiki/Log-normal_distribution) and [this comment](https://github.com/sympy/sympy/pull/16571#discussion_r273540554), standard deviation of `Lognormal` distribution cannot be zero. However, passing non-zero scale will make testing of `sample` difficult.
I did some debugging and found out that the standard `random` of python is used for sampling. So, for testing with correct parameters a provision to pass seed in `sample` should be allowed. 
Another way, to make testing easy is to allow 0 scale, though, which is conceptually wrong. 

#### Other comments
Please read [the comment below](https://github.com/sympy/sympy/issues/16741#issuecomment-487299782) for another reason for allowing seeds to be passed via `sample`.
