# 12055: Integrate pylama into sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12055](https://github.com/sympy/sympy/issues/12055) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2017-01-18 |
| **Updated** | 2019-03-13 |

## Body

Integrating pylama into [sympy](https://github.com/klen/pylama) could improve overall code quality of sympy codebase.

How I see that: first one could add pylama to system dependencies, configure pylama to run it on every travis run and add instruction to add pylama git hook in [Development workflow](https://github.com/sympy/sympy/wiki/Development-workflow) document.

Of course at the beginning we could have a pylama configuration that is more forgiving not to break existing code and hamper development, later we could refactor more and more code introducing more severe code inspection with that.

Do you see any drawbacks of such solution? Is there any reason not to do that? I know we now have custom code quality tests, but they cover very few PEP8 and PEP257 rules. In pylama all that checks would be free.

I could try to configure pylama in the project, but probably I could use some help from more experienced developer - I haven't done that in bigger projects yet, just for some small packages.
