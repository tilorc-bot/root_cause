# 16019: Overeager simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16019](https://github.com/sympy/sympy/issues/16019) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-02-18 |
| **Updated** | 2019-02-24 |

## Body

I'm not sure if this is intended, but it certainly is unexpected and I didn't see it in the list of pitfalls. I ran into this when I wanted to modify expressions in order to generate source code:

```
x = symbols("x")
egal = Wild("egal")
Pow = Function("Pow")
print(x.replace(pow(egal,2), Pow(egal,2)))
```
gives the in my opinion overeager result:
```
Pow(sqrt(x), 2)
```
Now imagine modifying a long expression where you want to replace all occurences of pow :-)

The same happens for arbitrary exponents:
```
print(x.replace(pow(egal,-2),Pow(egal,-2)))
```
gives:
```
Pow(1/sqrt(x), -2)
```
which isn't correct for x = 0.

Edit: version is:
```
>>> import sympy
>>> sympy.__version__
'1.3'
>>> 
```
