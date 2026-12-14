# 5169: All elements of .args should be Basic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5169](https://github.com/sympy/sympy/issues/5169) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2010-10-03 |
| **Updated** | 2019-04-24 |

## Body

There are two invariants that any .args attribute should uphold.  The first is that `Object.__class__(*Object.args) == Object`, i.e., you should be able to rebuild the object exactly by calling it with its .args.  Actually, strictly speaking, it should really be `Object.__class__(*Object.args, **Object.kwargs)`, where kwargs is assumptions or options or something.  We actually still need to fix that up once we completely dump the old assumptions. 

But other than that, the first invariant holds pretty well among Basic objects in SymPy (except for maybe issue #4305 ).  The second invariant is the one that is often violated.  It is that `all(isinstance(Basic.args, Basic)) == True` should hold, i.e., every element of .args should itself be a instance of Basic. This is so it will be easy to recurse through .args, because every element of .args will itself have a .args.  

Currently, many classes use tuples in their .args, violating this rule, and creating headaches like issue #5167 .  I know that Integral and Sum are two.  There might also be others.  The fix is to use the new Tuple container, which acts like a tuple but is also an element of Basic, so it works with .args.  

*Note*  .args itself should remain a tuple.  Only the elements need to be fixed.

Original issue for #5169: http://code.google.com/p/sympy/issues/detail?id=2070
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6307, #5336, #5167
Original owner: https://code.google.com/u/asmeurer@gmail.com/

