# 14806: Domain.is_positive (and friends) is a wrong interface

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14806](https://github.com/sympy/sympy/issues/14806) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-06-18 |
| **Updated** | 2019-02-09 |

## Body

By default, ``foo.is_positive(bar) == bar > 0``, see [this](https://github.com/sympy/sympy/blob/f3bba6cefdd047524f71bccb4a1295493c306acd/sympy/polys/domains/domain.py#L415).  Yet, this method (and is_negative and so on) are overloaded in subclasses to do very different things.

For example, [it returns](https://github.com/sympy/sympy/blob/f3bba6cefdd047524f71bccb4a1295493c306acd/sympy/polys/domains/expressiondomain.py#L200) ``bar.ex.as_coeff_mul()[0].is_positive`` for EX domain.  Or for [algebraic domains](https://github.com/sympy/sympy/blob/f3bba6cefdd047524f71bccb4a1295493c306acd/sympy/polys/domains/algebraicfield.py#L108): ``self.dom.is_positive(bar.LC())``.  You see the pattern.  It has nothing common with being positive in a mathematical sense and definition is more or less arbitrary (for real algebraic fields Domain's definition, probably, may be preferred).

