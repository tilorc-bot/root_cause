# 24304: To workaround dvipgn call

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24304](https://github.com/sympy/sympy/issues/24304) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2022-11-24 |
| **Updated** | 2022-11-24 |

## Body

Hello,

recently I have discovered issue with printing/preview.py on Windows machine, that dvipng subprocess call is just infinite stuck (no time-out, when it is called). I was able to workaround it by adding "--nogs" option.

Could you, please, consider to add the same and also bound subprocess calls within some time-out.

BR
