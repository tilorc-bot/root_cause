# 19528: Remove antlr generated files from the repository

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19528](https://github.com/sympy/sympy/issues/19528) |
| **State** | open |
| **Labels** | `parsing`, `parsing.latex`, `physics.mechanics` |
| **Opened** | 2020-06-11 |
| **Updated** | 2020-07-22 |

## Body

I think that we should remove the antlr generated files because it is not making the parser really standalone, and we always need to get huge changes to the script files whenever the grammar files are generated.

The other problem of antlr is that they contain the version information
https://github.com/sympy/sympy/blob/de62108d34a1265cc1b2b9c5155d6070b842b672/sympy/parsing/latex/_antlr/latexlexer.py#L455
Although for user side, I see it only raises some warnings for different versions and runs without much critical problems, but it is worse for the development side because using different version of `antlr` gives differently structured script files.

https://github.com/sympy/sympy/blob/de62108d34a1265cc1b2b9c5155d6070b842b672/sympy/parsing/latex/_build_latex_antlr.py#L78

I also notice that we are already removing the line 1~2 of the generated antlr script files because it contains personal information. 
So I have doubts whether antlr's automatic code generation was ever designed to be compatible with team development.

So I think that the only good option is to generate the antlr script files in runtime if the user have antlr installed in environment or is importable, and it can also be a good option to have sympy installable with antlr if some options are specified.
But I'm not sure how to make it possible with setup scripting.
