# 11700: Summation not giving a finite answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11700](https://github.com/sympy/sympy/issues/11700) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2016-10-07 |
| **Updated** | 2016-10-14 |

## Body

summation(sin(x)/x,(x,1,oo)) is not giving a finite answer it is instead returning  Sum(sin(x)/x, (x, 1, oo))
.The answer according to wolframalhpa the answer is (pi-1)/2.(https://www.wolframalpha.com/input/?i=Summation&rawformassumption=%7B%22F%22,+%22Sum%22,+%22sumfunction%22%7D+-%3E%22sinx%2Fx%22&rawformassumption=%7B%22F%22,+%22Sum%22,+%22sumvariable%22%7D+-%3E%22x%22&rawformassumption=%7B%22F%22,+%22Sum%22,+%22sumlowerlimit%22%7D+-%3E%221%22&rawformassumption=%7B%22F%22,+%22Sum%22,+%22sumupperlimit2%22%7D+-%3E%22infinity%22&rawformassumption=%7B%22C%22,+%22Summation%22%7D+-%3E+%7B%22Calculator%22%7D)

