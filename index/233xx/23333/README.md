# 23333: Clean up some of the layout in the docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23333](https://github.com/sympy/sympy/issues/23333) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2022-04-07 |
| **Updated** | 2022-04-08 |

## Body

The new Furo theme has made some layout issues in the docs more apparent. For instance, we have several pages which are just pointless table of contents pages. These are especially useless with the Furo theme because the theme already puts the global table of contents in the left sidebar and the page table of contents in the right sidebar. An example is https://docs.sympy.org/dev/reference/public/numbertheory/index.html, which is what you get when you click on "Reference Documentation / Number Theory" in the left sidebar. Ideally that would just take you directly to https://docs.sympy.org/dev/modules/ntheory.html. We should go through the pages and make sure the layout makes sense with the sidebars.

Another issue is that on the main page, the links to the top level sections are headers. This was done to make them big, but it is confusing to have them be actual headers because it gives them anchors (on hover), and gives useless navigation in the right sidebar. 

It's likely some individual pages also have useless headers (vis-à-vis the right sidebar) which are only apparent now that we have it. So we should go through the docs and see if everything makes sense. See also https://github.com/sympy/sympy/pull/23159/ for adding headers on API pages for each function definition.  

See the original discussion at https://github.com/sympy/sympy/pull/23159/#issuecomment-1078480215.
