# 24961: Bug in nested Piecewise evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24961](https://github.com/sympy/sympy/issues/24961) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-22 |
| **Updated** | 2026-08-03 |

## Body

If you run this:

```
p, q, a, b, c, d = symbols('p q a b c d')

x = Piecewise((a, p & q), (b, p), (c, q), (d, True))
y = Piecewise((1, x <= 1), (2, x <= 2), (3, True))
y
```

Then `y` evaluates to this clearly incorrect term:
![image](https://user-images.githubusercontent.com/122834577/227063323-20369d4a-02f9-49cd-931f-0c4cf09d95fc.png)

Have reproduced for versions `1.12rc1`, `1.11.1` and `1.10.1`. Might try fixing this myself over the weekend if I find time but I am new to this codebase so it might take a while. Would appreciate a workaround if anyone knows it, for now, since this is causing an issue in our production code.
