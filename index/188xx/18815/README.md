# 18815: TypeError instead of RuntimeError in interactive preview()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18815](https://github.com/sympy/sympy/issues/18815) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2020-03-10 |
| **Updated** | 2020-03-13 |

## Body

I started getting this error on some CI builds that execute notebooks with SymPy printing. Here is an example of the error:

```
---------------------------------------------------------------------------

RuntimeError                              Traceback (most recent call last)

~/miniconda3/envs/resonance-dev/lib/python3.8/site-packages/sympy/interactive/printing.py in _print_latex_png(o)

    194             try:

--> 195                 return _preview_wrapper(s)

    196             except RuntimeError as e:

~/miniconda3/envs/resonance-dev/lib/python3.8/site-packages/sympy/interactive/printing.py in _preview_wrapper(o)

     98         try:

---> 99             preview(o, output='png', viewer='BytesIO',

    100                     outputbuffer=exprbuffer, preamble=preamble,

~/miniconda3/envs/resonance-dev/lib/python3.8/site-packages/sympy/printing/preview.py in preview(expr, output, viewer, euler, packages, filename, outputbuffer, preamble, dvioptions, outputTexFile, **latex_settings)

    196         if not find_executable('latex'):

--> 197             raise RuntimeError("latex program is not installed")

    198 

RuntimeError: latex program is not installed

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)

~/miniconda3/envs/resonance-dev/lib/python3.8/site-packages/sympy/interactive/printing.py in _matplotlib_wrapper(o)

    131             try:

--> 132                 return latex_to_png(o, color=forecolor, scale=scale)

    133             except TypeError: #  Old IPython version without color and scale

~/miniconda3/envs/resonance-dev/lib/python3.8/site-packages/IPython/lib/latex
```

This is with Python 3.8, SymPy 1.5.1, and IPython 7.13.0, matplotlib 3.2.0.

From this build:

https://travis-ci.org/moorepants/resonance/jobs/658460123

Same error on this build too: https://travis-ci.org/moorepants/resonance/jobs/660446317 (but less informative).

SymPy hasn't changed versions since I had working builds (example https://travis-ci.org/moorepants/resonance/jobs/657311129) so I guess it may be a change in IPython, nbconvert, matplotlib or other library in the stack.
