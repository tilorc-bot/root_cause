# 9409: sympygamma.com fails to integrate an expression and asks to report an issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9409](https://github.com/sympy/sympy/issues/9409) |
| **State** | open |
| **Labels** | `SymPy Gamma` |
| **Opened** | 2015-05-18 |
| **Updated** | 2015-05-28 |

## Body

I enter the following into sympygamma.com input field:

integrate((sin(x/17) sin(x/15) sin(x/13) sin(x/11) sin(x/9) sin(x/7) sin(x/5) sin(x/3) sin(x))/x^9,(x,0,oo))

It's a Borwein-type integral, taken from Wolfram Mathematica documentation on its Integrate[] function: http://wolfram.com/xid/0mrb9e-iypuw5 (see "Neat Examples" section for expression and result).

sympygamma.com thinks for about a minute, then says "Looks like we've had a problem...Please report the issue to us so we can fix it!". So I'm reporting it here.

