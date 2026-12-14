# 22573: warning shows through during testing in geometry

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22573](https://github.com/sympy/sympy/issues/22573) |
| **State** | open |
| **Labels** | `Testing`, `Uncategorised` |
| **Opened** | 2021-11-30 |
| **Updated** | 2021-12-01 |

## Body

`test_point()` emits a warning even though it is in a `with warns(UserWarning);` block. Is this right?
```
sympy\geometry\tests\test_point.py[12] \sympy\geometry\point.py:148: UserWarning: Dimension of (0, 0) needs to be changed from 2 to 3.
  warnings.warn(message)
............                        [OK]
```
the test line is
```python
    with warns(UserWarning):
        assert Point.is_collinear(p3, Point(p3, dim=4))
```
