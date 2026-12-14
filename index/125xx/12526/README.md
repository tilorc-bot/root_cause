# 12526: Line wrapping latex equations in the qtconsole

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12526](https://github.com/sympy/sympy/issues/12526) |
| **State** | open |
| **Labels** | `IPython` |
| **Opened** | 2017-04-10 |
| **Updated** | 2021-03-11 |

## Body

Someone pointed out on Gitter that LaTeX printing in the qtconsole does not line wrap. It just flows off the screen, and cannot be scrolled. 

I wonder if we could use [breqn](https://www.ctan.org/pkg/breqn) to do some line wrapping. 

The only workaround I know is to use `pprint`. 
