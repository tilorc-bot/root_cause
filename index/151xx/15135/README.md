# 15135: Units in abbreviated form when using Latex printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15135](https://github.com/sympy/sympy/issues/15135) |
| **State** | open |
| **Labels** | `physics.units`, `printing`, `printing.latex` |
| **Opened** | 2018-08-23 |
| **Updated** | 2019-02-24 |

## Body

Hi there, 

I'm using *Mathjax* to print my equation in Latex, however I like to print my equations in **abbreviated form**. Is this possible to add this functionality? I was digging through the source code and I think this functionality can be added somewhere here.

https://github.com/sympy/sympy/blob/af7b5b23c8ecffeefa1e3452f5aec87a2d863e10/sympy/printing/latex.py#L1344

**EDIT**

Here's an example:

This is how it looks right now --> Units are displayed as `newton/millimeter2`
<img width="250" alt="schermafbeelding 2018-08-23 om 23 19 22" src="https://user-images.githubusercontent.com/621054/44552579-0b4f9f80-a72b-11e8-8b6e-c0503f87a636.png">

This is how I want it to look like (but then in latex form) --> Units are displayed as `N/mm2`
<img width="336" alt="schermafbeelding 2018-08-23 om 23 20 39" src="https://user-images.githubusercontent.com/621054/44552648-35a15d00-a72b-11e8-8614-911e95366dda.png">

Kind regards,

Gilles
