# 24205: Problem with `transpose(tan(θ))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24205](https://github.com/sympy/sympy/issues/24205) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-11-02 |
| **Updated** | 2022-11-12 |

## Body

Hi all,

I've just found a problem through the use of a library invoking the transpose of matrix blocks. Whenever "blocks" are real, of course the "transpose" should become inoperative. However I have problems with the transpose of the tangent of a symbol which is assumed to be real and which does not simplify.

Here is a minimal script showing the problem (run on Python 3.7.13)

```python
>>> from sympy import symbols, sin, tan, transpose
>>> θ = symbols("θ", real = True)
>>> transpose(tan(θ))
transpose(tan(θ))
>>> transpose(tan(θ)) == tan(θ)
False
>>> transpose(sin(θ))
sin(θ)
>>> transpose(sin(θ)) == sin(θ)
True
```

As you can see the behavior in case of `sin` is the expected one but not with `tan`. Do you have an idea to solve this problem please?

Thanks

