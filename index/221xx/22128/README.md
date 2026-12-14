# 22128: pylint checking

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22128](https://github.com/sympy/sympy/issues/22128) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2021-09-20 |
| **Updated** | 2023-03-02 |

## Body

As discussed in https://github.com/sympy/sympy/pull/22114#discussion_r711605651 there are some things that the current code quality check doesn't check. For example, redundant imports, which flake8 doesn't detect, but e.g pylint does.

Now, the question is, given that we add a pylint checker, which codes should we check for, and, hence, require, are not present in the code base? There is a long history of not enforcing a well-defined code style, like black, as sometimes having 81 characters in a line is better than the option and manual formatting can make things more readable, so probably the focus should be on actual code related things, not so much on formatting. Also, it is worth noting that pylint cannot always check everything, so there are quite a few "errors" found that actually are no errors. Hence, a careful selection should be done.

A list of all features that can be detected are at:
https://docs.pylint.org/en/latest/technical_reference/features.html

My suggestions:
* bad-indentation (W0311) (goes against what I said above, but actually not really a readability thing, sometimes there are 9 spaces instead of 8 at that is not really a benefit)
* unnecessary-semicolon (W0301)
* reimported (W0404)

Checked elsewhere, and, hence, not needed:
* missing-final-newline (C0304)
* trailing-newlines (C0305)
* trailing-whitespace (C0303)

It is of course easy to add checks later, but there will be quite some work to get rid of some of them in the first place.
