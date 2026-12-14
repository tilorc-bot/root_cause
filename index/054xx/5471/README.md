# 5471: Wiki page on running/writing tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5471](https://github.com/sympy/sympy/issues/5471) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `Testing`, `imported` |
| **Opened** | 2011-05-14 |
| **Updated** | 2019-04-23 |

## Body

I didn't find any documentation on running and writing tests for sympy. It would be nice to have a wiki page here at github (wiki/development/testing) to make testing easier for newbies. I would be happy to write one, but i would need some help with it or at least someone to review it.

I looked at the subject rather briefly and this is what i found out:

1. python setup.py test  runs all the tests (regular tests + doctests). It does not support any arguments and options. For more flexible testing you have to use programs in bin, for example bin/test. Here you can specify the name of the module you want to test. For even more flexibility you can go to a specefic module's directory and run files in test subfolder.
2. sympy uses some custom testing framework that is documented in sympy/utilities/runtests.py and is compatible with py.test ( http://doc.pytest.org/en/latest/ ).

Is this correct?

Original issue for #5471: http://code.google.com/p/sympy/issues/detail?id=2372
Original author: https://code.google.com/u/100384909468289777272/

