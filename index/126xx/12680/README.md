# 12680: N(x, y) only rounds numbers that are outside functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12680](https://github.com/sympy/sympy/issues/12680) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2017-05-27 |
| **Updated** | 2019-05-28 |

## Body

Using `N(x, y)` to round an equation to `y` significant digits only rounds numbers outside functions and leaves numbers inside functions un-rounded. 

The equation before rounding:
                                                                                      
`21.1103000640869⋅h + 10.4724082946777⋅h + 3.13671159744263⋅sin(2.47921991348267⋅π⋅t - 1.98505127429962) + 1.2009756565094⋅sin(3.99539756774902⋅π⋅t - 1.89478814601898) + 8.82532326731832`

The equation after rounding to 4 significant figures using `N(equation, 4)`:

`21.11⋅h + 10.47⋅h + 3.137⋅sin(2.47921991348267⋅π⋅t - 1.98505127429962) + 1.201⋅sin(3.99539756774902⋅π⋅t - 1.89478814601898) + 8.825
`

