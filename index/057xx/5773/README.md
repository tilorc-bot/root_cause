# 5773: Remove the cmp_to_key() helper function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5773](https://github.com/sympy/sympy/issues/5773) |
| **State** | open |
| **Labels** | `Bug`, `Python3`, `imported` |
| **Opened** | 2011-09-05 |
| **Updated** | 2015-04-17 |

## Body

```
A helper function, cmp_to_key, was introduced with commit d68d33. The problem was that Python 3 no longer supports the cmp() function, and it cannot be used as an argument in sort() or sorted(). The idea behind the helper function was to avoid those issues for the moment and leave it for the future. As Python 3 support is (mostly) in now, the future is now. :)

cmp_to_key should not be used any more. This probably means changing our __cmp__ methods to rich comparisons but I'm not sure yet so lets keep this as a first goal. I will work on this. I do consider it low priority, though, as it doesn't really impact any functionality. 

See also what Aaron said in this comment[1]: "It appears that in a lot of cases, compare_pretty is being used with cmp_to_key.  This is wrong.  It should just use default_sort_key (or some variation of sort_key())."
```

Original issue for #5773: http://code.google.com/p/sympy/issues/detail?id=2674
Original author: https://code.google.com/u/108713607268198052411/
Original owner: https://code.google.com/u/108713607268198052411/

