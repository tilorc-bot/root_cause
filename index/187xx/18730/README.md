# 18730: Mixture models and Mixture Distributions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18730](https://github.com/sympy/sympy/issues/18730) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-02-26 |
| **Updated** | 2020-07-20 |

## Body

I was going through a paper and came across this concept of mixture distributions and mixture model. Wolfram Alpha has mixture distributions and mixture models implemented. It would be great to see these concepts included in `sympy.stats`. 
Some refrences,
1. https://stephens999.github.io/fiveMinuteStats/intro_to_mixture_models.html
2. https://en.wikipedia.org/wiki/Mixture_model#General_mixture_model
3. https://reference.wolfram.com/language/ref/MixtureDistribution.html
4. https://reference.wolfram.com/language/ref/method/GaussianMixture.html

Initial steps would be do bring some use cases and thinking how can they be solved using current APIs and how will we design new APIs on top of them to make life easier.
