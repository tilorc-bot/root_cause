# 26184: Parsing strings with defined Symbols with special characters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26184](https://github.com/sympy/sympy/issues/26184) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-02-06 |
| **Updated** | 2024-03-26 |

## Body

Using `from sympy.parsing.sympy_parser import parse_expr` with predefined symbols works. 
However I had to work with imported parameter names as symbols, and they contained special symbols like minus (-).
As I have a list of the predefined parameters, where I cannot affect the naming, I am looking at a few solutions. 

The `parse_expr `relies on [`stringify_expr` ](https://github.com/sympy/sympy/blob/master/sympy/parsing/sympy_parser.py#L884) and `generate_tokens` form [Tokenize](https://docs.python.org/3/library/tokenize.html)
Here for example  `token.MINUS` is a separate token.

By removing all **illegal** characters it could be hard to match the results later with the parameter. A dictionary might  be
the only current solution where I map {'parameter-name':'parametername'}

I implemented a small test program that takes valid symbols with any character in the name and if found replaces the tokens 
with a token.NAME instead of a series of several tokens. 

It checks for unintended cases based on whitespace where one have the symbol `prod-uct` `prod - uct` should not be mapped.
The current test fails when a Symbol contains a whitespace, mapping the reverse. `prod -uct`  -> `prod-uct`. That is the last "test" in the attached code.  Still I do not think that a symbol should be allowed to have a space/whitespace, so it is an edgecase.
One can argue that chars like dot(.) minus(-) and plus(+) should not be a part of a Symbol, but in some cases it can make sense? 

It would then also make sense to style the defined symbols different when printing that it is clear that the character is not 
a part of the math, but part of the Symbol. 

The test code can surely be improved if it is at all relevant.
[tok.py](https://github.com/sympy/sympy/files/14182345/tok.py.txt)

The output of a run should yield : 
```
▶ python3 tok.py
=== Parse expressions with local_dict Symbols ===
product + 1
-duct + pro + 1
pro -duct +1
pro -duct +1
pro -duct +1
Symbols : pro-duct
pro-duct +1
pro -duct +1
Symbols : pro-duct
pro -duct +1
pro -duct +1
Symbols : pro -duct
pro-duct +1

```
For my current issue I think I can only revert to some kind of dictionary mapping, and if there are any hints let me know. 
If there is interest I can try to improve the code.
