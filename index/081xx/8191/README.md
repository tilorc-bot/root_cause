# 8191: I'd really love .diff() [and .jacobian()] to be fast

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8191](https://github.com/sympy/sympy/issues/8191) |
| **State** | open |
| **Labels** | `Performance`, `calculus` |
| **Opened** | 2014-10-03 |
| **Updated** | 2025-04-25 |

## Body

I have a problem that I'm working on. I have an 18 x 1 matrix of long expressions. I'd like to take the Jacobian of it with respect to 42 variables. I've let this operation run on my machine for 15 to 20 minutes with no sign of completion. If I can get it to work once, I can save to disk, but it'd be nice if a big Jacobian like this ran in a minute or less.

Here is the matrix which can be loaded with sympify: http://moorepants.info/misc/dis_eom.txt

And the tuple of 42 variables: http://moorepants.info/misc/partials.txt

@certik 

