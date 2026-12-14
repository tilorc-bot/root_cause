# 5446: Basic sums not solved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5446](https://github.com/sympy/sympy/issues/5446) |
| **State** | open |
| **Labels** | `Bug`, `Needs Better Patch`, `concrete`, `core`, `imported` |
| **Opened** | 2011-05-08 |
| **Updated** | 2021-11-19 |

## Body

The binomial theorem sum is not solved, nor the sum i_x_*i

This issue is related to 1028.

The patch works but there are some patches still needed to solve even more sums and cases.

The ones I need are the following (will post in another issues):
(gamma(x+1)/gamma(x)).simplify() = x
(p**(s-x)).match(1) == {p:1} #for s=Wild('s', exclude=[x])

A first draft patch for the second issue is provided(although commented) for revision and comments because it causes some tests to fail 

ps:sorry for submitting the patch in this way, I"m just coming back to the project and this way is easier for me now.

Original issue for #5446: http://code.google.com/p/sympy/issues/detail?id=2347
Original author: https://code.google.com/u/113978530372034429162/
Original owner: https://code.google.com/u/113978530372034429162/

