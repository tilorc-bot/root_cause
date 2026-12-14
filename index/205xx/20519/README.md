# 20519: Faster definition of a list of functions with common arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20519](https://github.com/sympy/sympy/issues/20519) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-12-01 |
| **Updated** | 2020-12-12 |

## Body

Hi,

Writing a system containing several functions of time, I realized how awkward it was (or I missed something?).
We have:
```
x,y,z,t=symbols('x,y,z,t')
#or
f,g,h=symbols('f,g,h',cls=Function)
#or
f=Function('f')(t)
```
**But not**
```
f,g,h=functions('f,g,h')(t)
f,g,h=symbols('f,g,h',cls=Function)(t)
```
**one has to write** (or using a map or something...)
```
f=f(t)
g=g(t)
h=h(t)
```
Which is IMHO too long. Therefore I am proposing:
```
f,g,h=symbols('f,g,h',function_of=t)
```
Of course `t` can be changed by a tuple, or embedded functions... as in
```
f,g,h=symbols('f,g,h',function_of=(x,y,z,t))
#or (embedded function)
psi=Function('\\psi')(t)
f,g,h=symbols('f,g,h',function_of=(psi,t)) 
```
Note that we don't need `cls=Function` anymore.

Then one can write as usual:
```
>>>f
f(t)
>>>f.diff()
Derivative(f(t),t)
...
```
The code is pretty simple, I will proposed a PR soon for comments.
Hope you like it.

Best
