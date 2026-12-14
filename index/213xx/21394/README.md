# 21394: Incorrect result from the series expansion of Subs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21394](https://github.com/sympy/sympy/issues/21394) |
| **State** | open |
| **Labels** | `Wrong Result`, `series` |
| **Opened** | 2021-04-28 |
| **Updated** | 2026-12-13 |

## Body

Series expansion of `f(x,y,z).diff(x).subs(y, g(x,z))` does not take the derivative of `point` of `Subs`, giving incorrect result :

![image](https://user-images.githubusercontent.com/52185322/116421415-c6844b00-a879-11eb-8026-bcff3a387e95.png)

The correct result which it should give is :

![image](https://user-images.githubusercontent.com/52185322/116421684-09462300-a87a-11eb-966b-5753ae571678.png)

