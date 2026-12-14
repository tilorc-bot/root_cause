# 23709: Unevaluated Expression and match not working as intended

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23709](https://github.com/sympy/sympy/issues/23709) |
| **State** | open |
| **Labels** | `unevaluated` |
| **Opened** | 2022-06-30 |
| **Updated** | 2022-07-07 |

## Body

***note***
This is an issue that came from SO. It highlights significant issues with parsing/handling an expression that is created in an `evaluate(False)` environment. It might be better to wrap such expressions in `UnevaluatedExpr` so routines know they are in non-standard format. I (smichr) give examples of trouble in comments below.
***/note***

Hello.

I have a parsed latex input, for example:  `4(10x-6)-7x >= 8x-15` created using 

```
with evaluate(False):
        parsed_input = recreate_expression(parse_latex(latex_input)).  ---   Debugger shows:  7*x + 4*(10*x + 6) >= 8*x + 15

```

I intend to extract all the coefficients and am making an expression of the form:  a(px+q)+bx+c >= rx+s.  using 

```
x = Wild("x",  properties=[lambda x: isinstance(x, Symbol)])
a = Wild("a",  properties=[lambda x: isinstance(x, Integer)])
p = Wild("p",  properties=[lambda x: isinstance(x, Integer)])
q = Wild("q",  properties=[lambda x: isinstance(x, Integer)])
b = Wild("b",  properties=[lambda x: isinstance(x, Integer)])
c = Wild("c",  properties=[lambda x: isinstance(x, Integer)])
r = Wild("r",  properties=[lambda x: isinstance(x, Integer)])
s = Wild("s",  properties=[lambda x: isinstance(x, Integer)])

expected_output = Ge(Mul(a, (p*x + q)) +b*x + c,  r*x + s)  ----  Debugger shows:   a_*(p_*x_ + q_) + b_*x_ + c_ >= r_*x_ + s_
```

When I do:
```
 matching = parsed_input.match(expected_output)
```
Very oddly, I get all the other coefficients correct except for a,p and q

Sometimes, I get  `1 * (40*x + 24)` and other times I get, `4 * (10*x + 6)`  (both of which are correct but I need to get the second form).

i.e I get a=1 , p=40, q=24 sometimes and other times I get a=4,p=10, q=6

Any help would be greatly appreciated

{posted here from [SO](https://stackoverflow.com/questions/72820168/weird-issue-found-trying-to-match-a-expression-with-a-input-that-has-paranthesis)}
