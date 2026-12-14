# 25676: Add features to Lark LaTeX Parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25676](https://github.com/sympy/sympy/issues/25676) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2023-09-12 |
| **Updated** | 2024-07-14 |

## Body

# Motivation

This issue is to keep track of the features that the current Lark LaTeX parser lacks.

This issue is the spiritual successor to #25364. The old issue mentioned many features which have since been added or decided against. This new issue will keep track of the features that users want, which are yet to be implemented.

## Derivatives

Derivative expressions are now supported in the Lark-based LaTeX parser, at the expense of being able to parse expressions like
`ab + df`.

## Apostrophe in Variable and Function names

There are quite a few tests where `'` is used in function or variable names:

* `expression = a'b+ab'`
* `expression = y''_1`
* `expression = y_1''`
* `expression = f'_1(x)`
* `expression = f_{1}''(x+y)`

## Matrices

Matrix support in the LaTeX parser is an old feature request, tracked in #14007 also.

Basic matrix support is yet to be added in the Lark LaTeX parser.

Basic support for things like `\begin{matrix}`, `\begin{smallmatrix}`, `\begin{array}`, and simple matrix operations like matrix addition, subtraction, multiplication, and division by a scalar would be a great place to start.
