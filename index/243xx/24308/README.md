# 24308: Contributor docs: there should be guidance for writing tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24308](https://github.com/sympy/sympy/issues/24308) |
| **State** | open |
| **Labels** | `Documentation`, `Workflow` |
| **Opened** | 2022-11-24 |
| **Updated** | 2022-11-29 |

## Body

I've just reviewed a number of recent open PRs and a common theme is new contributors not understanding what tests are or how to write them.

The contributing section of the docs mentions very briefly how to run the tests:

https://docs.sympy.org/latest/contributing/index.html#contributing
https://docs.sympy.org/latest/contributing/dev-setup.html#run-the-tests

That's a very short section though and could be expanded a lot to explain how to do useful things with pytest using e.g. `-nauto` and `--lf` which are extremely useful options. It also does not explain how to run the doctests.

The old Wiki page for development has more information about running the tests and also mentions the idea of writing tests but doesn't really explain how to do it or show any examples:
https://github.com/sympy/sympy/wiki/Development-workflow

There is no information anywhere about *writing* tests. Since this is a basic requirement for pretty much every PR it should be explained somewhere. In particular new contributors need to know the following things:

1. That pretty much every PR should have tests.
2. What the purpose of tests are in general.
3. How to run the tests locally and how to also interpret the CI output when tests fail.
4. Where to find the test code to look at it and also where to add more tests.
5. What sort of things should be tested.
6. How to write the tests and how to use things like `raises` etc.
7. That sometimes it is necessary to review or change the existing tests.
