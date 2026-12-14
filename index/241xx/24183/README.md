# 24183: Refine doesn't simplify piecewise conditions properly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24183](https://github.com/sympy/sympy/issues/24183) |
| **State** | open |
| **Labels** | `assumptions`, `functions.elementary.piecewise` |
| **Opened** | 2022-10-26 |
| **Updated** | 2022-10-26 |

## Body

Running the following code:

```
x = symbols('x', real=True)
f = 1/(1+x**2)**n
refine(simplify(Sum(f,(n,1,oo)).doit()), Q.nonzero(x))
```
Output is 
![image](https://user-images.githubusercontent.com/87801374/198127564-21aff642-90e2-41ea-8653-eea2b9c62cf0.png)

Run's fine if I do:
```
x = symbols('x', real=True, nonzero=True)
f = 1/(1+x**2)**n
simplify(Sum(f,(n,1,oo)).doit())
```
I get the output:
![image](https://user-images.githubusercontent.com/87801374/198127793-88a53da8-1f03-423e-9782-108e4bd6da20.png)

Not as big of an issue with this particular problem because the condition can be placed directly in the symbol, but when the piecewise conditions get p complicated, refine seems to be the only option to extract the desired expressions (Other than using .args and indexing to extract the condition but that seems far too inelegant).

Also tried using Q.positive(x) | Q.negative(x) but that didn't work either

I ~want to~ believe in refine() supremacy. Pls help.
