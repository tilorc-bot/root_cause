# 20495: init_printing() & preview() have latex inconsistency

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20495](https://github.com/sympy/sympy/issues/20495) |
| **State** | open |
| **Labels** | `printing`, `utilities` |
| **Opened** | 2020-11-26 |
| **Updated** | 2020-12-03 |

## Body

Within a notebook or spyder, after calling `init_printing()`, printing as png works like a charm.
However the `preview()` raises a `"latex program is not installed"`.
Of course I **don't have** `latex` in my PATH. But why the default `init_printing()` (or the created printer) is able to find it?
All the answers I saw, propose to install latex or adjust the path.
But it is awkward when it could be automatic.
IMHO, I think `preview`should follow the same strategy (including path).
Maybe it is `ipython` that does the print, hence the different strategies?


![image](https://user-images.githubusercontent.com/6706662/100344381-02706700-2fe1-11eb-86fc-ffb3946c1a51.png)


sympy 1.6.2, windows, Anaconda. Here within spyder.

Thanks

