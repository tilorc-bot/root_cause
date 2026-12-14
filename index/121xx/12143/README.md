# 12143: Implicit Real Root

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12143](https://github.com/sympy/sympy/issues/12143) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-02-10 |
| **Updated** | 2019-03-12 |

## Body

Hello,

I have been searching for a solution to having a negative real number being raised to a fractional exponent return the real root.  I understand there are functions which take care of this, but I am looking for something that would be implicit.  For example, if I derive a function using sympy and it contained a symbolic object to a fractional exponent.  If I then wish to integrate it with a negative bound of integration,, the principal root will be taken into account during this calculation.  I was hoping there could be a way to implicitly force the returned root to be the real valued root.  I could only think of changing the definition of **, maybe specifically within script.  I am open to all suggestions, or if a solution to this is available.  I have tried other algebraic software packages as well, and this seems to be a problem.  

Thanks in advance for your help.
