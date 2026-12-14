# 20253: Complex and real arguments for factorial2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20253](https://github.com/sympy/sympy/issues/20253) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-10-13 |
| **Updated** | 2025-02-19 |

## Body

Currently, `factorial2` does not support complex and real-valued arguments:

```julia
In [1]: factorial(1.5)
Out[1]: 1.32934038817914

In [2]: factorial2(1.5)
...
ValueError: argument must be nonnegative integer or negative odd integer
```

This identity from [Wolfram](https://functions.wolfram.com/GammaBetaErf/Factorial2/02/0001/) should work well enough:

![image](https://user-images.githubusercontent.com/34541656/95861806-9662d800-0d7f-11eb-8bb0-0dddeee5e08e.png)

