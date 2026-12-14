# 29747: vscode bundled stubs are broken

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29747](https://github.com/sympy/sympy/issues/29747) |
| **State** | open |
| **Labels** | `typing` |
| **Opened** | 2026-05-06 |
| **Updated** | 2026-11-01 |

## Body

I recently noticed that I couldn't make sense of the type hints I was getting in my vscode editor relative to what the types/classes were in the source code. After a non-trivial amount of frustration I noticed that in `~/.vscode-server/extensions/ms-python.vscode-pylance-2026.2.1/dist/bundled/stubs` there was a `sympy-stubs` which was overriding the types in the source code. Once I deleted that folder my types started to make sense. (I should probably use settings to tell pylance to ignore its stubs but I got more satisfaction from deleting it). At first I thought it was generated dynamically but there are other stubs in there for libraries I don't even use.

I realize that eliminating that is on pylance but it's probably worth putting in the readme. Also, it would certainly be better if a maintainer of sympy put in the request to pylance rather than an unaffiliated schmo like me, not to mention that it's not my place to do so.

Since pylance isn't actually open source I can't point to it in source but here's their github repo https://github.com/microsoft/pylance-release
