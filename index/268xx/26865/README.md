# 26865: init_session() breaks plotting in ipython unless plot() used first.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26865](https://github.com/sympy/sympy/issues/26865) |
| **State** | open |
| **Labels** | `interactive`, `plotting` |
| **Opened** | 2024-07-27 |
| **Updated** | 2024-07-27 |

## Body

I'm having a strange problem and I'm not seeing what's wrong. The symptom is that plotting is broken; it's like it skips the process of plotting and nothing happens. When I do `sympy.plot('sin(x)')`, no new window shows up and the command returns quickly showing a normal result (`<sympy.plotting.plot.Plot at ...`).  But no errors or warnings are emitted at any point. 

I bisected my start up scripts and the the line that breaks plotting is `sympy.init_session()`.

I played around a bit, and I was able to run `init_session()` without breaking plotting *if* I run `sympy.plot()` first, which works.

sympy 1.13.1
