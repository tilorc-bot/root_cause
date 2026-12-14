# 11668: Get rid of bare "except"s

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11668](https://github.com/sympy/sympy/issues/11668) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2016-09-27 |
| **Updated** | 2019-03-13 |

## Body

It looks like quite a few bare `except:` and `except Exception:` lines have crept up throughout the codebase. A few of these are OK (for instance, the ones in `runtests.py` are there to catch and report exceptions in the tests), but most should be replaced with an explicit exception, or rearranged so that the logic does not require checking for an exception. Even places where you really do want to catch all exceptions, `except Exception:` is usually better than `except:`, since the latter also catches things like `KeyboardInterrupt` and `MemoryError`, which you generally really do want to raise to the user. I didn't check all the instances in the code, but I can't think of an example where bare `except:` would be acceptable, excepting the case where there is a `raise` line in the except block. 

I've marked this as easy to fix. It does require a bit of work, however, as you'll need to understand what the code is doing in each instance to know how to fix it (or if it shouldn't be fixed).

