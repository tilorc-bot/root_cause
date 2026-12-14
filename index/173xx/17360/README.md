# 17360: Reals and Interval

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17360](https://github.com/sympy/sympy/issues/17360) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-08-07 |
| **Updated** | 2020-01-07 |

## Body

I started trying to implement #17280 and came up with an issue with applying the scheme to S.Reals which is currently implemented as
```python
class Reals(with_metaclass(Singleton, Interval)):
    def __new__(cls):
        return Interval.__new__(cls, -S.Infinity, S.Infinity)
```
I recall in some other places (maybe #8553 #10143 #11640) that this is considered by some contributors to be a hacky way of implementing Reals.

The problem this has with #17280 is that the args of the instance do not end up being the same as the args that are provided to the constructor.

If I was to change this what would be a better way to implement Reals? I see the motivation to subclass Interval but maybe that's not a good idea...
