# 21384: epath does not handle minus signs consistently compared to plus signs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21384](https://github.com/sympy/sympy/issues/21384) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-04-25 |
| **Updated** | 2021-05-19 |

## Body

I just discovered epath and am enthusiastically adding it to my tool kit.  However, I found the following cases where it does not handle minus signs consistently.  It seems to me that one standard path parameter should work in all cases, but depending on the number of minus signs, the path needs to be different to get the same result and even then, the results can be path dependent, (lines G and H).

The following is code that demonstrates my concerns.  There are two sets of examples, the first involving one sin function and the second set involving more complicated trig commands.  In both cases, the variations involve changing + signs to minus signs.

This code displays the results in 4 columns:  (1) a character indicating the corresponding code line, (2) the epath result, (3) what the epath reports when it is run, (4) No or Yes indicating whether I consider the epath reporting correct results.

There are four cases for why I've entered Yes/No values in column 4:  (a) path=standard, Yes:  I agree with how epath worked in these cases, (b) path=standard, No:  I disagree with how epath worked because it isn't handling minus signs the same way it handles plus signs, (c) path!=standard, Yes: This is the pattern that should be used to get what I think epath should have gotten with the standard path, (d) path!=standard, No:  Cases G and H:  This path gives close to what I think epath should have reported, but even these cases miss values that should have been reported.  Other path variations may report the missing value(s) in these cases, but that seems like an awkward way to handle these cases.

If there is a way to avoid this problem by changing my standard path parameter, it wasn't clear to me in the EPath grammer EBNF specification.

Note that line 'E' is the same as line 50 in the test_epathtools.py file with some rearranging to make it easier to compare with other lines here with sign changes.
```
from sympy.simplify.epathtools import epath
from sympy import E, cos, sin
from sympy.abc import t, x, y, z

standard = "/*/*/Symbol"  # path
print('A ', epath(standard,     sin(x + 1)), [],  'No')
print('A1', epath("/*/Symbol",  sin(x + 1)), [x], 'Yes')
print('B ', epath(standard,     sin(1 - x)), [x], 'Yes')
print('C ', epath(standard,    -sin(x + 1)), [x], 'Yes')
print('D ', epath(standard,    -sin(1 - x)), [],  'No')
print('D1', epath("/*/Symbol", -sin(1 - x)), [x], 'Yes')
print()
print('E ', epath(standard,        t + sin(x + 1) + cos(E + x + y)), [x, x, y], 'Yes')
print('F ', epath(standard,        t - sin(x + 1) - cos(E + x + y)), [],        'No')
print('F1', epath("/*/*/*/Symbol", t - sin(x + 1) - cos(E + x + y)), [x, x, y], 'Yes')
print('G ', epath(standard,        t + sin(1 - x) + cos(E - x - y)), [x, y],    'No')
print('G1', epath("/*/*/*/Symbol", t + sin(1 - x) + cos(E - x - y)), [x],       'No')
print('H ', epath(standard,        t - sin(1 - x) - cos(E - x - y)), [x],       'No')
print('H1', epath("/*/*/*/Symbol", t - sin(1 - x) - cos(E - x - y)), [x, y],    'No')
```
I'm using Python 3.8.5 and sympy 1.8.
