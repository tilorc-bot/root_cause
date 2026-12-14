# 20111: Major issues to work in the stats module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20111](https://github.com/sympy/sympy/issues/20111) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-09-19 |
| **Updated** | 2020-10-10 |

## Body

SymPy's stats module has developed a lot in recent times and I'd encourage making it more robust. I'd like to compile up some ideas and basic features that can be possibly added to stats. Any new features or additions to stats are always welcomed.

Some primary issues to work on:

1. Provide an easy interface for creating custom distributions. Although sympy provides a lot of distributions, I'd like to have an easy way of creating any distribution of my own choice(and ensure with a simple check that the distribution is actually valid) and use it to compute `E`, `P`, `cdf`, `variance`, etc. Look at `ContinuousDistributionHandmade`, `DiscreteDistributionHandmade`, etc. for reference. Issue for references: https://github.com/sympy/sympy/issues/19959

2. Adding `doit` method in symbolic classes of `Variance` and `Covariance`. `variance` and `covariance` functions are currently computed using `moment` which needs to changed and link them to their respective symbolic classes by adding a `doit`. Reference PR: https://github.com/sympy/sympy/pull/19957

3. Fixing the algorithm of computing expectation of Joint RVs. The current implementation works only for an indexed Joint RV, which should also be extended for computing the expectation of Joint RV (using ExpectationMatrix). Issue for reference: https://github.com/sympy/sympy/issues/19952. PR for reference:  https://github.com/sympy/sympy/pull/19957

4. The density functions gives the wrong result while passing a number that isn't in its set. Some text assumes that density outside the distribution set it 0. Reference issue: https://github.com/sympy/sympy/issues/20031

5. Improving and cleaning the symbolic `Density` class. 

Some new features that can be added:

1. Transformation of Random Variables: There are many distributions that depend on each other. For example:
     *  If N ~ Normal(0, 1), then Y = exp(N) ~ LogNormal(0, 1)
     *  If N ~ Normal(mu, sigma), then Y = aX+b ~ Normal(a*mu + b, |a|*sigma)
     Reference issue: https://github.com/sympy/sympy/issues/6654, https://github.com/sympy/sympy/issues/20079#issuecomment-694890977

2. Adding a symbolic class of `CDF`. See other symbolic classes for reference.

3. Adding assumptions of dependence between random variables. Presently, there isn't any way of defining the assumption between any two or more random variables that they are dependent on each other. Related issue https://github.com/sympy/sympy/issues/11429. Reference PR: https://github.com/sympy/sympy/pull/17387

I will keep updating the list according to the discussions.
