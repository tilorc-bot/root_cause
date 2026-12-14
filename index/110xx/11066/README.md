# 11066: Float to integer, printer bug?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11066](https://github.com/sympy/sympy/issues/11066) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2016-04-29 |
| **Updated** | 2019-05-09 |

## Body

that must a stupid question but I have come accross the following thing: I have a variable result that contains 45.0000 as sympy.core.numbers.Float that I want to convert into an integer. However, calling int(result) returns 44 as well as Integer
see snapshot
anyone with an idea, what could be causing this

![float_to_int_sympy](https://cloud.githubusercontent.com/assets/4107563/14930658/472031f0-0e2b-11e6-84b8-0ecbbaabf0ce.png)

Aaron Meurer @asmeurer 15:01
what is result._mpf_?

Lyonnet @dibus2 15:01
Out[30]: (0, 6333186975989759L, -47, 53)

Aaron Meurer @asmeurer 15:02
I see. So the number is really this
 In [51]: import mpmath

In [52]: mpmath.mpf((0, 6333186975989759, -47, 53))
Out[52]: mpf('44.999999999999993')
i.e., it’s 44.99999999
but for whatever reason, Float is rounding when it prints
srepr does the right thing

