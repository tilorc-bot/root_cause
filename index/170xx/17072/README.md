# 17072: [Discussion]: Column buckling calculations in continuum mechanics module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17072](https://github.com/sympy/sympy/issues/17072) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2019-06-23 |
| **Updated** | 2026-03-05 |

## Body

As we plan to implement column buckling calculations in the continuum mechanics module, here is what I have thought of regarding the API and its implementations:
The API can be seen from the stage -II of the proposal [here](https://docs.google.com/document/d/1LOtMTr9cCrzQ8_OnKrgkZs8wFS9N9PxlR10h3aKG0jg/edit#)
I think we need some discussions regarding how the API looks and how it would work.

Since the beam calculations are different from those of Column, we would require a different class which probably would be a subclass of `Beam`.
Some initial questions:
- Is there any good source from where some additional research could be done?
- I have found only 4 end-conditions: pinned-pinned, pinned-fixed, fixed-fixed, pinned-free.
   Are there any other end-conditions?
- Although we won't be implementing indeterminate columns, I would still need to study about 
   it, to make the code extensible to it in future.
 
@jashan498 @moorepants @oscarbenjamin 
