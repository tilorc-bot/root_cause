# 17729: is_integer produces random results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17729](https://github.com/sympy/sympy/issues/17729) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-10-14 |
| **Updated** | 2019-10-14 |

## Body

I want to do symbolic computations with non-commuting variables. Each variable `a` has a degree `deg(a)`. Even if the degree is again symbolic, I want SymPy to know that it's an integer so that expressions of the form `(-1)**(2*deg(a))` are simplified to `1`. Here is the kind of code I'm using:

```
class deg(Function):
    def _eval_is_integer(self):
        return True

myvars = symbols("a b c", commutative = False)

for x in myvars:
    # y = deg(x)
    # print " ", y, y.is_integer
    y = 2*deg(x)
    print y, y.is_integer
```
It produces apparently random results:
```
Python console for SymPy 1.4 (Python 2.7.15-64-bit) (ground types: python)
Python 2.7.15+ (default, Oct  7 2019, 17:39:04) 
[GCC 7.4.0] on linux2

>>> execfile("example.py")
2*deg(a) False
2*deg(b) True
2*deg(c) True
>>> execfile("example.py")
2*deg(a) False
2*deg(b) False
2*deg(c) True
>>> execfile("example.py")
2*deg(a) True
2*deg(b) False
2*deg(c) True
```
This happens with both Python and PyPy, and also if caching is turned off. Uncommenting the two lines that are commented out in the code produces the expected result, i.e., `is_integer` always gives `True`. With commuting variables the problem doesn't appear.
Am I missing something here, or is this a bug in SymPy?
