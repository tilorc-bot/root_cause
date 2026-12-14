# 4600: documentation day issues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4600](https://github.com/sympy/sympy/issues/4600) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `imported` |
| **Opened** | 2009-07-01 |
| **Updated** | 2019-04-24 |

## Body

```
Here are some questions of grammar and other suggestions for documentation
to check out. I haven't given the file references but these things should
be easy to grep for:

Questions
===============
DummyNumber, resp. it's --> ?should `resp.` be `esp.` (for especially)? and
it's should probably be its
association to-> association of
Springer-Verlang->Springer-Verlag?
for file holen->for file, hole_n?
rnd if necessary->round if necessary?
viwer->is that how it is really spelled in the script?
strings to mixin->it's confusing as written; also, what does 'mixin' mean?
cooks functions->creates function

which does          }
inherit after basic }-> this is confusing

Suggestions
============
where the word tuple is used, see if what is really intended is iterable
refer to equations/expressions in the same way, e.g. eq, eqn, or expr
standardize the reference to numbers like inf and nan (e.g., which
sometimes appears as NaN)
```

Original issue for #4600: http://code.google.com/p/sympy/issues/detail?id=1501
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

