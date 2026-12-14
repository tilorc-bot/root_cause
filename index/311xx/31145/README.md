# 31145: Looping over a Union gives repeated elements when the parts overlap

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31145](https://github.com/sympy/sympy/issues/31145) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-17 |
| **Updated** | 2026-11-18 |

## Body

**Problem**

If the sets inside a Union have some elements in common, then iterating over the Union will give you those common elements more than once. A set should never have any repeats.

**Example**

```python
>>> from sympy import Union, Range
>>> u = Union(Range(0, 5), Range(3, 8))
>>> list(u)
[0, 3, 1, 4, 2, 5, 3, 6, 4, 7]
>>> sum(u)
35
```

3 and 4 appear twice, so the sum is incorrect. There's no error, just a wrong answer.

**Expected**

Each element should appear once:

```python
>>> list(u)
[0, 3, 1, 4, 2, 5, 6, 7]
>>> sum(u)
28
```

**Same problem with infinite sets**

```python
>>> from itertools import islice
>>> from sympy import oo
>>> u = Union(Range(0, oo, 2), Range(0, oo, 3))
>>> list(islice(u, 8))
[0, 0, 2, 3, 4, 6, 6, 9]
```

0 and 6 both appear twice, as they are both even and a multiple of 3. Expected: `[0, 2, 3, 4, 6, 9, ...]` with each element once.

**Cause**

`Union.__iter__` is:

```python
return roundrobin(*(iter(arg) for arg in self.args))
```

This takes one element from each part in turn. That's useful, as it still works if a part is infinite. It never checks that it hasn't already given out an element, so the shared ones are repeated.

**Version**

- sympy master at 475d07861d (1.15.0rc2.post9.dev0)
- Python 3.13.7
- Windows 11
