# 16066: Printing consistency

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16066](https://github.com/sympy/sympy/issues/16066) |
| **State** | open |
| **Labels** | `printing`, `printing.latex`, `printing.mathml`, `printing.pretty` |
| **Opened** | 2019-02-24 |
| **Updated** | 2019-04-05 |

## Body

It would be useful to easily see the output for different expressions. Right now, the four(?) "visible" printers are pretty printer with Unicode, pretty printer without Unicode, LaTeX and MathML presentation.

I'm not really sure how and where this should be implemented but if one can put Sympy expressions into a list and then generate a HTML page with a table like:

Expression  |  Unicode-pretty  | ASCII-pretty | LaTeX-image | rendered MathML

that would be very useful for checking the consistency of the output and also detecting where things must be added/improved.

If nothing else it should be useful as a script to run locally, but I think that it may be used to demonstrate the capabilities of Sympy in the area as well.
