# 4460: Switch to Maxima-like simplification functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4460](https://github.com/sympy/sympy/issues/4460) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `simplify` |
| **Opened** | 2009-03-31 |
| **Updated** | 2021-11-19 |

## Body

bc.. I think it would be a good idea if we, for a future release, adopt similar simplify functions to 
those found in Maxima. These are:
radcan - http://maxima.sourceforge.net/docs/manual/en/maxima_7.html#Item_003a-radcan ratsimp - http://maxima.sourceforge.net/docs/manual/en/maxima_12.html#Item_003a- ratsimp
rootscontract - http://maxima.sourceforge.net/docs/manual/en/maxima_21.html#Item_003a- rootscontract
trigexpand - http://maxima.sourceforge.net/docs/manual/en/maxima_15.html#Item_003a- trigexpand
trigrat - http://maxima.sourceforge.net/docs/manual/en/maxima_15.html#Item_003a-trigrat trigreduce - http://maxima.sourceforge.net/docs/manual/en/maxima_15.html#Item_003a- trigreduce
trigsimp - http://maxima.sourceforge.net/docs/manual/en/maxima_15.html#Item_003a- trigsimp

Although when I first started using Maxima I greatly missed Simplify and FullSimplify from 
Mathematica I have grown to quite like them. Each function has a specific purpose, helping to 
eliminate the amount of 'black magic' required to simplify an expression.

By adopting this 'notation':
- We get tests, as many Maxima simplification tests will automatically apply to SymPy;
- simplification code is broken down into semi-logical segments (and Maxima can be used as inspiration, algorithm wise for each of these segments);
- users know exactly _what_ to expect each function to do; in the words of the GiNaC devs: 
  "simplify is evil";
- we can still combine these functions together to produce a 'FullSimplify' or 'Simplify' function 
  so existing code continues to work.

p. Original issue for "#4460":https://github.com/sympy/sympy/issues/4460: "http://code.google.com/p/sympy/issues/detail?id=1361":http://code.google.com/p/sympy/issues/detail?id=1361

p. Original author: "https://code.google.com/u/111560553046880738986/":https://code.google.com/u/111560553046880738986/

p. Original owner: "https://code.google.com/u/111560553046880738986/":https://code.google.com/u/111560553046880738986/

