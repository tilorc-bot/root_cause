# 30586: Abs.as_leading_term crashes when the argument has a nested Abs inside it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30586](https://github.com/sympy/sympy/issues/30586) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-25 |
| **Updated** | 2026-09-25 |

## Body

Hey, found this while working on the Min/Max limits fix in #30569.

Abs doesn't have an _eval_as_leading_term method, so if you nest an Abs inside another Abs, it just blows up:

from sympy import Abs, symbols
x = symbols('x', real=True)
Abs(x**2 - Abs(x)).as_leading_term(x)
# NotImplementedError: Abs has no _eval_as_leading_term routine

This actually bites you in real code, not just this toy example. Min/Max with 3 or more arguments builds itself as Min(Min(a, b), c), and when you .rewrite(Abs) that, you end up with an Abs nested inside another Abs:

from sympy import Min, limit, oo
Min(x, x**2, x**3).rewrite(Abs)
# x**3/4 + x**2/4 + x/2 - Abs(x**3 - x**2)/4
#   - Abs(x**3/2 + x**2/2 - x - Abs(x**3 - x**2)/2)/2

limit(Min(x, x**2, x**3), x, 0)          # NotImplementedError
limit(Min(x, x**2, x**3), x, 0, dir='+') # NotImplementedError
limit(Min(x, x**2, x**3), x, oo)         # NotImplementedError
limit(Min(x, x**2, x**3), x, 0, dir='-') # 0  — works?! so it's inconsistent too

Heads up — this isn't actually caused by #30569, it's a pre-existing bug. I checked nd it reproduces the exact same way on plain SymPy 1.14.0, no Min/Max needed at all. #30569 just happens to be what makes people run into it, since 3-argument Min/Max is a pretty normal thing to write.

Would be great if Abs had a proper _eval_as_leading_term, at least for the case where it can figure out the sign of its own argument (even recursively through another Abs). That'd fix limit(Min(x, x**2, x**3), x, 0) giving 0 cleanly from either direction and at infinity too.

Tested on SymPy master / 1.15.0.dev (the branch with #30569 on it), but again — not dependent on it.
