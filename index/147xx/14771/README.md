# 14771: Functions and Exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14771](https://github.com/sympy/sympy/issues/14771) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-06-03 |
| **Updated** | 2019-02-10 |

## Body

To begin: I teach math at university and I find sympy and pythontex very useful for reasons I imagine are obvious to you.

Suppose I have the following python script.
```python
from sympy import *
var('x')
latex((sin(x))**2) == r'\sin^{2} {\left(x\right)}` # Up to some insignificant whitespace
latex((ln(x))**2) == r'\log {\left(x\right)}^{2}` # Up to some insignificant whitespace
```
That is, `(sin(x))**2` is rendered as *sine squared x* and `(log(x))**2` is rendered as *log x squared*. Until recently, I believe that the logarithms would have followed the trigonometry functions in placing the exponent near the function. I imagine this change is related to the recent changes related to allowing `log` to be rendered as `ln` and the various rendering options for inverse trigonometric functions.

I'm familiar with the various notations, and I imagine I'll be able to distinguish whether or not `\log^2 x` means `\log(\log(x))` or `(\log(x))^2` by the context. I'm also comfortable with using operator precedence to disambiguate the competing interpretations of, say,  `\log(x)^2`.

I also believe the non-stem students I teach are entirely capable of learning to navigate the intricacies of notation and operator precedence. But they come to first-year courses without that knowledge, and I haven't the time to give it to them. As a result, I take the strategy of always writing something that seems to have the least potential for ambiguity and/or requires the least consideration of operator precedence. So, in such first-year classes I write:
```latex
3 x % Never
3 \cdot x % Always

\ln x % Never
\ln (x) % Always

\ln^2 (x) % Never
{\ln (x)}^2 % Never
(\ln(x))^2 % Always

% Lots of other stuff
```
I immediately concede that the above may be highly opinionated and that opinions can differ. But is it possible for the printing to easily support a broader range of settings? I was glad to see the inclusion of the `ln_notation` option (for my students, but in my heart it will always be `log`). I'd like to be able to do something like:

```python
latex((ln(x))**2, exponent_with_function_heresy=True) == r'\ln^2 (x)'
latex((ln(x))**2, know_operator_precedence_or_suffer=True) == r'{\ln(x)}^2'
latex((ln(x))**2, be_kind_to_the_first_year_students=True) == r'(\ln(x))^2'
```
Is there any technical/other objection to these possibilities?
