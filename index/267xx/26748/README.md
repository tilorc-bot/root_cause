# 26748: Printing Parsed Mathematica Code exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26748](https://github.com/sympy/sympy/issues/26748) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2024-06-27 |
| **Updated** | 2026-03-06 |

## Body

Parsing this function causes an exception with Rational mathematica function

m = parse_mathematica("Plus[Times[Rational[1, 3], Power[Global`x, 3]], Times[-1, Cos[Global`x]]]")
print(str(m))

File "sympy/printing/precedence.py", line 68, in precedence_Rational
    if item.p < 0:
AttributeError: 'Rational' object has no attribute 'p'

I did a quick dirty fix but I'm not sure if it's correct

def precedence_Rational(item):
    if hasattr(item, 'p') and item.p < 0:
        return PRECEDENCE["Add"]
    return PRECEDENCE["Mul"]

After fixing the issue I found another one Globals' are being parsed as another variable and Globals are part of the variable name:

parse return this function:
Global**3*x**3*(Rational(1, 3)) - cos(Global*x)


and the correct function is this:
x**3*(Rational(1, 3)) - cos(x)

I did another quick dirty fix and removed Globals'  from the name:

str("Plus[Times[Rational[1, 3], Power[Global`x, 3]], Times[-1, Cos[Global`x]]]").replace("Global`", "")



