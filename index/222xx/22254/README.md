# 22254: Limited support for CodeBlock.cse()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22254](https://github.com/sympy/sympy/issues/22254) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2021-10-11 |
| **Updated** | 2021-10-17 |

## Body

Currently only CodeBlocks of only Assignments are supported for common subexpression extraction. I have the following suggestion to allow .cse() to work for arbitrary CodeBlocks with minimal effort:

Add support for Return as the last argument of a CodeBlock (fairly straightforward)

When the cse method is called, parse the CodeBlock arguments as follows:

- If an arg is an Assignment, open a list if none is opened and add it to the list.
- If an arg is a Return, add it to the list, close the list, replace the previous Assignment(s) with a CodeBlock of that list and call .cse() on that CodeBlock.
- If an arg is not an Assignment, close the list (see above).
- If an arg is an Assignment with a lhs the same as an Assignment already in the list, close the list(see above), open a new one and add it to the list.
- If an arg has the .cse() method, call it.

The If, For and While AST types can straightforwardly have cse() support now by calling cse() on their "body" attribute as those are ensured to be CodeBlocks.

While I appreciate this does not give the optimal CSE, it gives a CSE for any arbitrary CodeBlock (that I could think of). Specific "inter-CodeBlock " optimizations can be added when an Issue is opened. 

Looking forward to receive feedback before I implement this and attempt a pull request.
