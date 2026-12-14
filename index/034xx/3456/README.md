# 3456: Fu interface beautified (was: trigonometric rewriting)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3456](https://github.com/sympy/sympy/issues/3456) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `simplify` |
| **Opened** | 2007-09-12 |
| **Updated** | 2021-11-19 |

## Body

bc.. Julius:
I need to evaluate typically expressions like:

sin(x) cos(y) = 1/2( sin(x-y) + sin(x+y)  )

but i only found sin(x+y) = sin x cos y+ cos x sin y, and similar
stuff

So my question is obviously:
is it somewhere implemented?

If not, where to do so? It would be nice if it could be implemented in
Sin or ApplySin, but if i look how exp/x)exp(y)=exp(x+y) is
implemented, it is done in Mul. But all kind of such multiplication
rules are coded in Mul it will get huge. And will have to be redefined
when ever a new function is added.

So what can i do?

p. Original issue for "#3456":https://github.com/sympy/sympy/issues/3456: "http://code.google.com/p/sympy/issues/detail?id=357":http://code.google.com/p/sympy/issues/detail?id=357

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

