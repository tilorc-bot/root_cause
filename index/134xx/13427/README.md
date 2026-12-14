# 13427: add gotchas note about Python bool vs SymPy Boolean behavior

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13427](https://github.com/sympy/sympy/issues/13427) |
| **State** | open |
| **Labels** | `Documentation`, `core`, `logic` |
| **Opened** | 2017-10-10 |
| **Updated** | 2019-02-28 |

## Body

Right now,  adding or multiplying Python booleans with SymPy arrays raises a `TypeError` (BooleanAtom not allowed in this context). Please change this such that booleans behave like the respective integers (0 or 1):

``` Python

from sympy.abc import x
assert True*x  == x
assert False*x == 0
assert True+x  == 1+x
assert False+x == x
```

It is specified in [PEP 285](http://legacy.python.org/dev/peps/pep-0285/) (which introduced the bool type) that booleans should just behave like integers except for printing (boldface mine):

> This PEP proposes the introduction of a new built-in type, bool, with two constants, False and True.  The bool type would be a straightforward subtype (in C) of the int type, and **the values False and True would behave like 0 and 1 in most respects** (for example, False==0 and True==1 would be true) except repr() and str().  […]

Also see [Python’s data model](https://docs.python.org/3/reference/datamodel.html) (boldface mine):

> There are two types of integers:
>
> Integers (int)
>
>	[…]
> 
> Booleans (bool)
>
>	These represent the truth values False and True. The two objects representing the values `False` and `True` are the only Boolean objects. **The Boolean type is a subtype of the integer type, and Boolean values behave like the values 0 and 1, respectively, in almost all contexts**, the exception being that when converted to a string, the strings `"False"` or `"True"` are returned, respectively.

I see no reason why SymPy should not adhere to this.

Some practical problems arising due to this:

* The user needs to make a pointless conversion.

* The resulting error may be difficult to find, in particular if some other function only returns booleans some times, but otherwise returns integers.

* It leads to inconsistencies:

	``` Python
	
	1*True*x  # no error
	True*1*x  # no error
	x*True*1  #    error
	x*1*True  #    error
	True*x    #    error
	```

* Many other Python modules adhere to this standard and thus combining them with SymPy can cause problems. For example, if you have a NumPy array of integers that can only be 1 or 0, it may be wise to make this a boolean array (instead of a regular integer array). The same goes for NumPy arrays resulting from piecewise logical operations. Elements of these arrays cannot be directly used together with SymPy.
