# 18933: Multinomial coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18933](https://github.com/sympy/sympy/issues/18933) |
| **State** | open |
| **Labels** | `Enhancement`, `functions` |
| **Opened** | 2020-03-23 |
| **Updated** | 2024-02-17 |

## Body

I think that multinomial coefficient can be added
It won't be difficult, but the conflicting notations between mathematica and maple is making it confusing.

Some people prefer to use
- ![image](https://user-images.githubusercontent.com/34944973/77272609-f6673380-6cf4-11ea-911e-70d0526f4101.png)

while some other people prefer to use
- ![image](https://user-images.githubusercontent.com/34944973/77272641-08e16d00-6cf5-11ea-8233-583e4f2d9ce7.png)

assuming that n is loosely the summation of each k.

So it should be chosen that which kind if definition is the best
And if the second one is chosen, I think that I should rather make it like 
![image](https://user-images.githubusercontent.com/34944973/77273070-0895a180-6cf6-11ea-9ed6-e38119f1d571.png) mechanically, so it won't really be much convenient than choosing the first one. But this can be consistent with the definition of binomial.

Some references:
- https://en.wikipedia.org/wiki/Multinomial_theorem
- https://dlmf.nist.gov/26.4
- http://functions.wolfram.com/GammaBetaErf/Multinomial/
- https://www.maplesoft.com/support/help/Maple/view.aspx?path=combinat%2Fmultinomial
- https://reference.wolfram.com/language/ref/Multinomial.html
