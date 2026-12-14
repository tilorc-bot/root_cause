# 8097: Allow symbols and relationals in ask

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8097](https://github.com/sympy/sympy/issues/8097) |
| **State** | open |
| **Labels** | `assumptions`, `logic` |
| **Opened** | 2014-09-25 |
| **Updated** | 2014-09-25 |

## Body

Symbols can be booleans, (like `Symbol('x') & Symbol('y')`). We should allow them directly in `ask`. Right now you have to wrap them all with `is_true`, which is annoying. The same for relationals (`Eq`, `<`, etc.). 

I would personally just remove the type check. Garbage in, garbage out, and don't make user's lives more difficult by forcing them to wrap unrecognized things that actually are booleans with `Q.is_true` (which I feel like shouldn't even exist, but maybe it's still useful). 

