# 8045: make all NaN is_* properties that are now None -> False (including is_complex)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8045](https://github.com/sympy/sympy/issues/8045) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-09-15 |
| **Updated** | 2014-09-28 |

## Body

I believe the answer to S.is_Q should apply the following logic:

```
if no part of S is in Q:
    return False
if all parts of S are in Q:
    return True
return None
```

So S.NaN.is_positive should be False: NaN never appears amongst
the postive numbers in the same way that S.NegativeOne never
appears amongst the positive numbers. Returning False has no
other implication about what the object _is_, only what it is not.
None should be returned in a case like Dummy(nonnegative=1).is_positive
since nonnegative might be 0 or positive.

Returning None means "I don't know, ask someone else." When expressions
which could lead to a NaN are encountered _eval_is_ routines should
return False instead of None

so that all routines should not have to be queried to determine
what the expression is. e.g. if an expression zero*unbounded is
encountered False can be returned and this should make it easier to
return a result for whatever attribute is being sought for that
expression.

Also make sure that NaN.is_complex is False.

