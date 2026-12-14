# 13432: Argmax/Argmin as operators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13432](https://github.com/sympy/sympy/issues/13432) |
| **State** | open |
| **Labels** | `Critical`, `core`, `functions` |
| **Opened** | 2017-10-11 |
| **Updated** | 2026-01-19 |

## Body

The last few days I have been trying to write my equations in Sympy. It works all well up to the point where I want to write an argmax operator defined over a discrete space.

Normally, if argmax is the terminal operation, one can just use solveset or differentiate and find the argument maximizing the value. 

However, in this case argmax is just part of a much larger equation. I have tried subclassing Function and have it evaluate directly which argument maximizes (e.g. max(domain, key=func)). Another thought I had was inversing the function and using the maximum, but unfortunately my function is non-injective.

I am at a loss at how to proceed, as I can't quite follow all the intricaties of the Sympy code. I am desparetely looking for information on how I could contribute.

My thoughts are: allowing the operator to be part of a larger equation, and having it delay evaluation until there is just, say, one free symbol. I'm just wondering why Argmax/Argmin have not yet been implemented; pardon me.
