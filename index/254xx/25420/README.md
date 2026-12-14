# 25420: [GSoC] Logarithm bases for `\lg` and `\log`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25420](https://github.com/sympy/sympy/issues/25420) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-25 |
| **Updated** | 2023-07-30 |

## Body

## Background

The ANTLR LaTeX Parser currently parsers `\log` as base `e`, and `\lg` as base 10. While writing the Lark Parser, I wondered how useful this is, because I've only seen `\log` to denote log base 10, and `\lg` as the binary logarithm (i.e., log base 2) in computational complexity-related things.

ANTLR cites ISO 80000-2:2019 as its reference for why `\lg` uses base 10.

When I asked my GSoC mentor @Upabjojr about this, he said that he too believes that `\log` should use base `e`.

### History

Support for `\lg` was added in #23618. In that PR, the base for `\log` was also changed from 10 to $e$, citing the default of the LaTeX printer.

The reasoning given for using `\lg` to mean was

>There seems to be an ISO standard https://en.m.wiktionary.org/wiki/lg#Usage_notes but it’s not widely used in English-language literature. I learned it to be base 10 in China.

But I'm not sure how much weightage we should give to the ISO standards argument, since there is also an [ISO standard about typesetting math which says that symbols like e should be upright](https://en.wikipedia.org/wiki/ISO_31-11#Exponential_and_logarithmic_functions). However, almost no one in mathematics follows that convention.

## Lark Parser

As of right now, I've preserved the ANTLR choice of bases in the Lark rewrite, but once again, I wanted to get the community's thoughts on what base the logarithm should use for both `\log` and `\lg`.
