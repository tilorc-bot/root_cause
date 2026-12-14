# 29023: Documentation Link in "Introductory Tutorial" points to broken 2013 external site

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29023](https://github.com/sympy/sympy/issues/29023) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2026-01-27 |
| **Updated** | 2026-09-01 |

## Body

Hi, I found a documentation issue while going through the SymPy 1.14.0 docs.
In the "Exercises" section of the Introductory Tutorial, there is a link: "The website for that tutorial is here."
**Issue:**
This link directs users to an old 2013 website where the math rendering is broken (e.g., it shows \sqrt{8}. instead of the square root symbol). This is confusing for new users trying to learn the syntax.
**Suggested Fix:**
Since the external resource is broken/outdated, we should either:
★Remove the link entirely if the content is covered elsewhere in the current docs.
Or, ★add a warning note that the external site is deprecated.

I would like to work on fixing this. Let me know which approach is preferred!

The link: https://docs.sympy.org/latest/tutorials/intro-tutorial/preliminaries.html

![Image](https://github.com/user-attachments/assets/f8cc08c1-9af0-4fe1-bf63-ec1217c73646)
![Image](https://github.com/user-attachments/assets/2a6b6859-4593-4937-8e1c-c5af8e1e9081)
