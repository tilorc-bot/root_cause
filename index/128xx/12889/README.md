# 12889: Wrong result for Lie-group differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12889](https://github.com/sympy/sympy/issues/12889) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2017-07-04 |
| **Updated** | 2020-03-05 |

## Body

Sympy version 1.0, Python 3, Linux platform.

A DE called the "skydiver equation" relies for its solution on the Lie-group library of dsolve().

The DE: g+u'(t) = k * u(t)^2

(Describes the velocity WRT time of a skydiver falling through the atmosphere.)

The correct solution, after removal of an unnecessary constant: v =  -sqrt(g)*tanh(sqrt(g)*sqrt(k)*t)/sqrt(k)

The error solution provided by Sympy's current dsolve(): v =  -sqrt(g)/(sqrt(k)*tanh(sqrt(g)*sqrt(k)*t))

An example Python script is attached as a text file, as well as a numerical solution script as a sanity check to be sure the solution is correct.

Wolfram Alpha provides the correct solution (http://www.wolframalpha.com/input/?i=dsolve%5Bg%2Bu%27(t)+%3D+k+u(t)%5E2%5D).

Attachments (rename .txt -> .py after downloading):

[terminal_velocity_numeric.txt](https://github.com/sympy/sympy/files/1122913/terminal_velocity_numeric.txt)
[terminal_velocity_symbolic.txt](https://github.com/sympy/sympy/files/1122912/terminal_velocity_symbolic.txt)

Copies of these files can also be downloaded from:

https://arachnoid.com/temp/terminal_velocity_symbolic.py

https://arachnoid.com/temp/terminal_velocity_numeric.py
