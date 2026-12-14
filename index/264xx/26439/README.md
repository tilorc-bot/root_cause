# 26439: better replace() for matching partial subexpressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26439](https://github.com/sympy/sympy/issues/26439) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-04-01 |
| **Updated** | 2024-04-04 |

## Body

Given example:

```python
from sympy import Function, Wild, symbols

delta_c = Function("delta_c")
VC = Function("VC")
a,b,c = symbols('a b c')

expr = VC(a,b)*VC(c,b)
wi, wj, wk, ww = symbols("wi wj wk ww", cls=Wild)
expr = expr.replace(VC(wi, wk) * VC(wj, wk) ,  delta_c(wi, wj))
expr
```
$\displaystyle \delta_{c}{\left(a,c \right)}$

Nothing special happens. Replace works as expected.

```python
expr = VC(a,b)*VC(c,b)+5
expr = expr.replace(VC(wi, wk) * VC(wj, wk) ,  delta_c(wi, wj))
expr
```
$\displaystyle \delta_{c}{\left(a,c \right)} +5$

Again replacement on the subexpression works.
```python
expr = VC(a,b)*VC(c,b)*5
expr = expr.replace(VC(wi, wk) * VC(wj, wk) ,  delta_c(wi, wj))
expr
```
$\displaystyle 5 \text{VC}{\left(a,b \right)} \text{VC}{\left(c,b \right)}$

This is unexpected to me since I thought replace would replace it again and leave the 5 as it is. A quick workaround to this is adding another wildcard, i.e.
```python
expr = VC(a,b)*VC(c,b)*5
expr = expr.replace(VC(wi, wk) * VC(wj, wk) *ww, ww* delta_c(wi, wj))
expr
```
$\displaystyle 5 \delta_{c}{\left(a,c \right)}$

Then I get my expected result, but adding another wildcard results in quiet a loss of performance on more complicated replacements and equations. Is there a better/faster way to do this kind of replacement?

Best,
APN
