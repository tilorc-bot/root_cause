# 25384: Improve docstring for EncodedCNF

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25384](https://github.com/sympy/sympy/issues/25384) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2023-07-17 |
| **Updated** | 2023-08-02 |

## Body

This is an internal class used to speed up the new assumptions. When I was starting GSoC I had trouble understanding how it worked because of the lack of a docstring. Giving it a docstring with an example section would help future developers understand its purpose. In particular, I'd like to see examples with `data` and `encoding`. 

It might also be nice to add a method that unencodes it for the purpose of helping developers in the process of debugging/understanding code. 

https://github.com/sympy/sympy/blob/a76b02fcd3a8b7f79b3a88df50c19eb7aee33c17/sympy/assumptions/cnf.py#L402-L453
