# 27058: Wrong limit for EllipticK function on branch cut

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27058](https://github.com/sympy/sympy/issues/27058) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2024-09-12 |
| **Updated** | 2024-09-12 |

## Body

Consider this example
```
>>> limit(elliptic_k(2+I*x), x, 0, "+")
elliptic_k(2)
>>> limit(elliptic_k(2+I*x), x, 0, "-")
elliptic_k(2)
```
As can be seen through [wolfram](https://www.wolframalpha.com/input?i=limit+calculator&assumption=%7B%22F%22%2C+%22Limit%22%2C+%22limit%22%7D+-%3E%220%22&assumption=%22FSelect%22+-%3E+%7B%7B%22Limit%22%7D%2C+%22dflt%22%7D&assumption=%7B%22F%22%2C+%22Limit%22%2C+%22limitfunction%22%7D+-%3E%22EllipticK%282+%2B+I*x%29%22)

We are missing something i.e. `((2 I) Sqrt[Pi] Gamma[5/4])/Gamma[3/4]`

<img width="213" alt="image" src="https://github.com/user-attachments/assets/7af302cb-86bf-4004-9e1d-68fc8aba0ec3">

