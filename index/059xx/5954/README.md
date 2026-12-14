# 5954: Removing sorting of Add.args and Mul.args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5954](https://github.com/sympy/sympy/issues/5954) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2011-11-19 |
| **Updated** | 2019-04-22 |

## Body

```
The code of the method 'flatten` of the class 'sympy.core.add.Add'
contain the following lines.

        # order args canonically
        # Currently we sort things using hashes, as it is quite fast. A
        # better solution is not to sort things at all - but this needs
        # some more fixing. NOTE: this is used in primitive, too, so if
        # it changes here it should be changed there.

        newseq.sort(key=hash)   <-- this line.

Thus the arguments of Add sorted by their hashes, while __new__ method calling, that is in constructor.

>>> Add(x, y)
x + y

>>> Add(x, y).args
(y, x)          <-- _args are sorted by hashes

>>> Add(y, x)
x + y           <-- printer system sort arguments independently

This sorting of arguments affects the calculation of the hash of the object
'Add' itself: by default the realization of the Basic.__hash__ is
calcullated as a hash of tuple of hashes of its arguments.
As it is related with the hashes therefore it is influent to compare
functions. So, when I tried to remove this line of sorting, I will get

>>> x + y == y + x
False

It is also related with commutative topics (as a flatten function itself
too).

Probably we still need to remove this sorting of arguments from a 'flatten' code and
reorganize other related things such as hash calculation or
commutativity in a right way.

For the last, as I understand, we need only to encapsulate this sorting
only where it is needed: at the hash function for commutative parts.

Summary the first stage for it:
  - remove sorting from Add.flatten (that is while construct Add object)
  - place it to the Add._hashable_content

See discussion in the mail list: http://groups.google.com/group/sympy/browse_thread/thread/314b6f1841c00907
```

Original issue for #5954: http://code.google.com/p/sympy/issues/detail?id=2855
Original author: https://code.google.com/u/109448925098397033296/
Original owner: https://code.google.com/u/109448925098397033296/

