# 7749: Implement rule-based integrator (Rubi) 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7749](https://github.com/sympy/sympy/issues/7749) |
| **State** | open |
| **Labels** | `integrals`, `integrals.rubi` |
| **Opened** | 2014-07-18 |
| **Updated** | 2019-02-14 |

## Body

Here is the website with all the rules:

http://www.apmaths.uwo.ca/~arich/

see the [document](http://www.apmaths.uwo.ca/~arich/A%20Rule-based%20Knowledge%20Repository.pdf) which explains how it works. We need to implement #7748 first, as there are over 5000 rules. But otherwise it should be quite straightforward. Each rule comes with a set of conditions, and the rules are mutually exclusive, so either no rule applies, or exactly one rule applies. Our new assumption system should be able to handle the conditions. The algorithm is to simply keep applying the rules until either we are done, or can't find any rule that applies. I played with Rubi in Mathematica, and typically one requires up to 5 passes (i.e. rule replacements) to solve all integrals that I tried (maybe some complicated integrals require more). It's very fast.

Motivation:
- The rules applying is very robust and fast (after #7748 is fixed), so it should always be tried first, only if the rules can't do it, then the general algorithms should be used
- In practice, it might actually solve all the integrals eventually
- the result of Rubi are expressions that are simpler and more canonical/symmetric
- the integration algorithm doesn't work like a black box, but rather a set of well defined rules are used, that can be independently verified, even automatically by differentiating the right hand side and comparing
- step by step solution can be shown (great for teaching and debugging)

Steps:
- Get this working for just a few algebraic rules, typed in manually (that's the hardest part)
- Automatically convert the ~5000 rules from Mathematica syntax to sympy syntax

Things that we need:
- #7748 
- `Q.free_of(a, x)`
- `Q.is_positive(4*b*c-a)`
- `Q.is_integer(n)`

Maybe few more things. 

