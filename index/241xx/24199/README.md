# 24199: Rewrite doesn't switch trig to hyperbolic functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24199](https://github.com/sympy/sympy/issues/24199) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2022-10-30 |
| **Updated** | 2023-12-26 |

## Body

Running the following code:
```
coth(x).rewrite(cot)
```
Output is
![image](https://user-images.githubusercontent.com/87801374/198899278-1e66ca3f-de66-43e2-970a-4bdb2d91644f.png)

Expect to get 
![image](https://user-images.githubusercontent.com/87801374/198899460-a0e3ec9f-92f1-4ee9-8375-f81a4a369008.png)

or 

![image](https://user-images.githubusercontent.com/87801374/198900105-910d63a3-5c10-433f-aebd-ce8f893d2466.png)

