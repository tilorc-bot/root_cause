# 3260: writing a Mathematica parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3260](https://github.com/sympy/sympy/issues/3260) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `parsing` |
| **Opened** | 2007-06-17 |
| **Updated** | 2021-04-11 |

## Body

bc.. We were thinking with Mateusz that it needn't be that difficult to write a
Mathematica parser to have either a Mathematica interpreter, or better a
Mathematica convertor to Python and then we will just write a simple
interface to translate calls to Mathematica modules to SymPy classes.

There is a code from 1990 to convert Mathematica 1.2 to LISP (lisp is very
easy to parse): http://www.cs.berkeley.edu/~fateman/mma1.6/ and a documentation here: http://http.cs.berkeley.edu/~fateman/papers/lmath.ps If this goal is not that difficult, it is worthy, because then anyone,
accostumed to Mathematica could switch to SymPy immediatelly and also we
could easily use all the libraries written for Mathematica, many of which
are opensource - we would just translate them to Python and include them in
the modules.

So it all depends how difficult it is to write a parser and then convertor,
or at least an interpreter.

BTW, there is also a nice set of papers here: http://http.cs.berkeley.edu/~fateman/papers/

p. Original issue for "#3260":https://github.com/sympy/sympy/issues/3260: "http://code.google.com/p/sympy/issues/detail?id=161":http://code.google.com/p/sympy/issues/detail?id=161

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

