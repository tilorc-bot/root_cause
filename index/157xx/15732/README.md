# 15732: Generalization of vector module to n-dimensional vectors and dyads

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15732](https://github.com/sympy/sympy/issues/15732) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2019-01-04 |
| **Updated** | 2019-01-23 |

## Body

I need an n-dimensional equivalent for the 3d-vectors and dyads in `sympy/vector`.
Of cause, not all parts of it can be generalized ( e.g. the cross-product ) but the scalar and outer products would still work. I guess that the present classes would inherit from their n-dimensional parents and implement the additional 3D-specific stuff, including special predefined coordinate systems and so on.
I am not aware of any previous attempts at implementing this and will start doing it.
**(Please tell me if I overlooked something !)**.
In a first step, I will create an n-dimensional (stripped down) copy of the existing module and not touch the original code.
In a second step, the duplication should be removed by making the present 3D version a subclass of the newly created classes.


 
