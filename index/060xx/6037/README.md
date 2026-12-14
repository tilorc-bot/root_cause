# 6037: Pretty print of tall factorials should give tall !'s

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6037](https://github.com/sympy/sympy/issues/6037) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `printing` |
| **Opened** | 2011-12-22 |
| **Updated** | 2021-11-19 |

## Body

```
We currently have

In [1]: factorial(x**2/2)
Out[1]: 
⎛ 2⎞ 
⎜x ⎟ 
⎜──⎟!
⎝2 ⎠ 

In [2]: factorial2(x**2/2)
Out[2]: 
⎛ 2⎞  
⎜x ⎟  
⎜──⎟!!
⎝2 ⎠  

And similarly for ascii.  We should print these with tall !'s.  In ascii, this is obvious how to do: just make the top part | and the last row ., like

/ 2\|
|x ||
|--||
\2 /.

or maybe

/ 2\ |
|x | |
|--| |
\2 / .

For unicode, I will have to research how to make it look nice.
```

Original issue for #6037: http://code.google.com/p/sympy/issues/detail?id=2938
Original author: https://code.google.com/u/asmeurer@gmail.com/

