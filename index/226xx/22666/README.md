# 22666: Test that classes are printable and srepr:able

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22666](https://github.com/sympy/sympy/issues/22666) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2021-12-13 |
| **Updated** | 2021-12-15 |

## Body

It seems like there should be a test in test_args that all classes are printable (in the sense that str, srepr, latex and pretty does not give an error) and that `srepr` of the object can be used to recreate the same object. The printable, I know how to implement (although it is currently not the state of the code), but for the second it is not that simple.

Using `sympify` will not work for all classes it seems. Especially vectors that are recreated as a member of its parent system, e.g. `sympify(srepr(C.i))` will complain that the member `i` is not available. Using `eval` will require all imports to happen at the top level and not inside the test-functions (as is sometimes the case now). This may be the most feasible approach, but there are some duplicate class names I think.

Any ideas or opinions?
