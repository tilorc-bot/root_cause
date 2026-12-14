# 22953: Deprecate "useless" methods in physics.units

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22953](https://github.com/sympy/sympy/issues/22953) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `physics.units` |
| **Opened** | 2022-01-29 |
| **Updated** | 2022-01-31 |

## Body

Edit: the following methods in `Dimension` was marked as "useless" and are deprecated

    list_can_dims
    inv_can_transf_matrix
    can_transf_matrix
    dim_can_vector
    dim_vector
    dim
    is_consistent

### Original issue ###

There are a number of methods in `physics.units` that are marked as useless, e.g. 
https://github.com/sympy/sympy/blob/68022011872a20c27abd047125e5feb8ce3289cc/sympy/physics/units/dimensions.py#L573-L578

Some of these are deprecated, others are not. 

To be able to remove these at some stage, all methods that are mentioned as useless should be deprecated.
