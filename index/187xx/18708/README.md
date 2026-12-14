# 18708: Work on the DFT isomorphism classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18708](https://github.com/sympy/sympy/issues/18708) |
| **State** | open |
| **Labels** | `discrete` |
| **Opened** | 2020-02-22 |
| **Updated** | 2020-03-24 |

## Body

I have started the project #15804 first to address the inconsistency of how sympy is using a different notation of DFT than other libraries,
But when I started working on it, it looks like making Cooley-Tukey scheme to work for any DFT isomorphism class was more complicated.

I didn't know anything about algebra back then and stalled the PR too much long because of this. So I'll make that as an issue and close the PR.

The issues to resolve here are
1. Generalizing sympy's DFT algorithm to different isomorphism classes.
2. Adjusting the cooley-tukey algorithm to work with different isomorphism classes
such that we can have a framework (like Mathematica) to compute in any notations of DFT used in the world.

I have left some work in #15804 if someone is interested in helping this out.
