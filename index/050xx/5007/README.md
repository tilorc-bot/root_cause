# 5007: more efficient core

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5007](https://github.com/sympy/sympy/issues/5007) |
| **State** | open |
| **Labels** | `Enhancement`, `Performance`, `core`, `imported` |
| **Opened** | 2010-04-20 |
| **Updated** | 2021-11-19 |

## Body

```
This should result in a considerable speed improvement. I think it could be
done using a dict (or set) for Add() and commutative Mul() or a list for
noncummutative Mul() (maybe another type should be created for this). 

The main motivation is that we can reuse already created objects. This
would annihilate the current overhead of recreating the whole symbolic tree
after any operation. Example:

Add(<1000 args>) + x

currently recreates an Add() with 1001 args for immutability's sake. This
could be done in-place, just adding x.

Quoting Pearu from issue 3461 :

"""
1) __hash__ needs to use include class name to hash computation, otherwise
you'll get the same hash for expressions like 'x*y', 'x+y'. Also, I would
sort Add.items() before computing hash, this ensures that one always
gets the same hash value. Saving hash value is a nice trick. I wonder
how this compares to the code in sandbox/core?
2) using dict as Add base makes Add mutable, there should be a big warning
about not changing Add objects in place.
3) in the current core Add.flatten, Mul.flatten actually use dict-s to
canonize expressions.
4) the order of dict keys may be variable for the same expression, not sure
if it will be a problem in other places than __hash__...
"""

So Add() already uses dicts internally, just to make tuples after any
operation instead of reusing them. What a waste.

Fabian told me that ginac also uses dicts internally. And he also thinks
that this is essential to become comparative to other CAS. Opposed to him,
I think that this should not be to hard to implement. :) But a painful
amount of test-fixing is probably inevitably.

We need to think how to prevent people from doing nasty things with the
internal mutable data structure without regenerating the hash. A thin
wrapper could solve this. Or we just force args() to return a tuple (which
would offer great backward compatibility), but I think we should expose
more flexibility in the long run. Maybe only as a private attribute for
those who know what they are doing?
```

Original issue for #5007: http://code.google.com/p/sympy/issues/detail?id=1908
Original author: https://code.google.com/u/Vinzent.Steinberg@gmail.com/
Referenced issues: #3461

