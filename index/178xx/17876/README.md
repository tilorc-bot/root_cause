# 17876: Substitution of non-commutative symbols with MatrixSymbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17876](https://github.com/sympy/sympy/issues/17876) |
| **State** | open |
| **Labels** | `NonCommutative`, `matrices.expressions` |
| **Opened** | 2019-11-11 |
| **Updated** | 2021-01-21 |

## Body

I want to create MatrixSymbol expressions from existing non-commutative symbol expressions. I tried to substitute all the non-commutative symbols in the existing symbol expression with MatrixSymbol, but it failed. Thus, I had to adopt another approach based on parse tree and string matching, which was very complicated. Is there any easier way to do the substitution? Or within the sympy package, is it possible those kinds of substitution can happen with necessary updates? 

The failed substitution and error message show as follows. 

<img width="538" alt="Screenshot 2019-11-11 at 3 18 25 PM" src="https://user-images.githubusercontent.com/44243908/68618301-05acb980-0497-11ea-8b4c-0404fe832038.png">
<img width="626" alt="Screenshot 2019-11-11 at 3 18 34 PM" src="https://user-images.githubusercontent.com/44243908/68618338-16f5c600-0497-11ea-93d5-93f33e469a5a.png">


