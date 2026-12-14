# 10456: Reorganize documentation to separate API references from prose.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10456](https://github.com/sympy/sympy/issues/10456) |
| **State** | open |
| **Labels** | `Documentation`, `Easy to Fix` |
| **Opened** | 2016-01-24 |
| **Updated** | 2026-11-13 |

## Body

While working on #10341 I came to the conclusion that I think the docs need some reorganization to be clearer and provide natural places for "prose" documentation that spans multiple modules. Here are some perceived needs:
- There is no clear place to add non-tutorial prose documentation that isn't tied to a specific module.
- Prose documentation is often mixed with the API reference for a specific module, with the API ref detracting or clouding the prose.
- Prose documentation serves to teach about concepts where as API references teach about the technical details of specific functions, classes, and methods. These two doc styles are often used for different learning purposes and a user may not want to see both at once.
- We have a very long list of module references that are organized by rst file name, not offering any clear organization to find what you want.
- The SymPy User's Guide title is misleading. The tutorial is more of a user's guide and provides much more information.
- It isn't clear what information should go in the Wiki and what should go in the docs. For example, we have SymPy papers pages on both the wiki and the docs. We need some guidelines for choosing one or the other.
- The "Development Tips" seems to have similar content as the "User's Guide" and it isn't clear where the best place for that material should be.
- The "Special Topics" may be the area needed for adding documentation on bigger topics or it may need to be merged into the modules reference.

Some proposals:
- Separate the prose documentation from the API reference but use cross referencing.
- Remove, merge, or make a place for the various odd topics in the top level of the docs.
- Develop a guildeline to show whether something should go in the WIKI or docs.sympy.org.
- Organize the modules reference in ABC order with some hierarchy.  

I'm curious if others think the docs could use some reorganizing? If so, we can hash out a new structure here.

