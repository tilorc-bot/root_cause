# 27455: Enhance Documentation for factorint with Detailed Examples

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27455](https://github.com/sympy/sympy/issues/27455) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-07 |
| **Updated** | 2025-01-07 |

## Body

Description
The factorint function in the sympy.ntheory module is an essential tool for integer factorization. While the current documentation provides a basic overview, it lacks illustrative examples showcasing various use cases, detailed outputs (e.g., verbose mode), and error-handling scenarios. Adding these examples would improve the clarity and usability of the documentation, aligning it with the style of other well-documented functions like ecm and qs.

Proposed Enhancements
Here are the proposed examples to include:

1. Prime Number Just Under the Limit
>>> from sympy.ntheory import factorint
>>> factorint(99991, limit=100000)
{99991: 1}


Similarly, examples also include:
2. Perfect Square or Cube
3. Verbose Output
4. Explicit Errors for Invalid Inputs

We have to update  the .. autofunction:: factorint section in the [SymPy Ntheory Documentation](https://github.com/sympy/sympy/blob/master/doc/src/modules/ntheory.rst).

If this proposal aligns with the documentation standards, I am happy to submit a PR for the changes.
