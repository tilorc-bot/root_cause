# 7713: Pluralization of few geometry methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7713](https://github.com/sympy/sympy/issues/7713) |
| **State** | open |
| **Labels** | `Needs Decision`, `geometry` |
| **Opened** | 2014-07-08 |
| **Updated** | 2016-09-13 |

## Body

If `is_collinear` is used as `Point.is_collinear(*other_points)` and not `pt.is_collinear(*with_some_other_points)`, it should be `are_collinear` instead. Since `is_collinear` is already under production version, one way of doing it would be to deprecate it and add a new method called `are_collinear`.

Similarly new methods should also be changed.
- `is_coplanar` -> `are_coplanar`
- `direction_cosine` -> `direction_cosines` (arguments too)
- `direction_ratio` -> `direction_ratios` (arguments too)

