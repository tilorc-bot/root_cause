# 17909: Incorrect implementation of latex Complement with Union

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17909](https://github.com/sympy/sympy/issues/17909) |
| **State** | open |
| **Labels** | `printing.latex`, `sets` |
| **Opened** | 2019-11-15 |
| **Updated** | 2019-11-17 |

## Body

`ImageSet(Lambda(_n, _n*pi + pi/12), Integers) \ Union(ImageSet(Lambda(_n, 2*_n*pi + 5*pi/4), Integers), ImageSet(Lambda(_n, 2*_n*pi + 7*pi/4), Integers), ImageSet(Lambda(_n, 2*_n*pi + 3*pi/4), Integers), ImageSet(Lambda(_n, 2*_n*pi + pi/4), Integers))` is shown as S1 \ S2 u S3 .... instead of S1 \ (S2 u S3).

And this complement is not simplified. Should be just `ImageSet(Lambda(_n, _n*pi + pi/12), Integers)`
