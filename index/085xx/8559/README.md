# 8559: Issue  #2803 still does not appear to result in a readable and reasonable solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8559](https://github.com/sympy/sympy/issues/8559) |
| **State** | open |
| **Labels** | `integrals`, `integrals.transforms` |
| **Opened** | 2014-12-04 |
| **Updated** | 2019-03-24 |

## Body

As an example, the Fourier Transform of `(e^-n*x , x=>0)` is `1/sqrt(2*pi)*(1/(n-ik))`. 
Using : `fourier_transform(exp(x*-n),x,k, noconds=False)`
Got Result =0. This is incorrect, largely I think due to the interval -oo to oo. By hand, this discontinuous equation is calculated as two parts around 0. 
Also output had the warning: Expected a delimiter (at char 34), (line:1, col:35)
  FormatterWarning,
Using the source code as below (which allows limits to be set), 
`1/sqrt(2*pi)*Integral(a*exp(-n*x)*exp(b*I*x*k), (x, 0, oo)).subs(a,1).subs(b,1).doit()`
the result is not an especially readable solution, but correct. 
Result: `1/(n(-ik/n + 1))`, which of course is `1/(n-ik)` simplified. 
1. It would be useful to be able to add limits of integration to account for discontinuous functions.
2. It is easier to copy the LaTex code as an output (print(latex(Integral(etc))) into an editor and then read...would having the latex format AND the present output be useful?
3. In the source code, I do not understand why the formula lacks the co-efficient `1/sqrt(2*pi)`. 
[http://en.wikipedia.org/wiki/Fourier_transform#Other_conventions
](http://en.wikipedia.org/wiki/Fourier_transform#Other_conventions
)

Apologies if the suggestions are not appropriate -- am newish to Python. 

