# 24920: Some CI job names are too long to view in full via the GitHub UI

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24920](https://github.com/sympy/sympy/issues/24920) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2023-03-16 |
| **Updated** | 2023-03-16 |

## Body

Following #24291, which renamed some CI jobs, the names of these jobs are now too long to easily view in full through the GitHub UI. These jobs should be renamed to shorter names.

See [this comment](https://github.com/sympy/sympy/pull/24291#issuecomment-1470805043) (from which the below image is taken).

![](https://user-images.githubusercontent.com/1159732/225435968-e4460ddd-fc96-41fb-a8c9-9346dfb2be22.png)

My suggestions would be:
- `optional-dependencies` -> `optional-deps`
- `test-pyodide` -> `tests-pyodide`
- `tests-other-python` -> `tests-other`
- `doctests-other-python` -> `doctests-other`
