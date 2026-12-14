# 23300: Improve SEO by adding meta description to pages

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23300](https://github.com/sympy/sympy/issues/23300) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2022-03-31 |
| **Updated** | 2022-04-03 |

## Body

_This will likely be a long-term improvement because the meta description (1-2 sentences) for each page probably needs to be written manually. Perhaps we could use a machine learning algorithm to generate a suggested summary for each page. Then, as people have time, they could tweak each auto-generated summary to read more naturally._

In terms of search engine optimization (SEO), one thing that Lighthouse notes that the pages are missing is a meta description: "Meta descriptions may be included in search results to concisely summarize page content." I learned that [Sphinx can support meta descriptions](https://docs.readthedocs.io/en/stable/guides/technical-docs-seo-guide.html) using reStructuredText like

```
.. meta::
    :description lang=en:
```

[Read The Docs states](https://docs.readthedocs.io/en/stable/guides/technical-docs-seo-guide.html#use-meta-tags):
>Typically search engines will use the first few sentences of a page if no meta description is provided.

So if we don't supply anything, search engines will extract some text from the page. As these Google search results for "sympy solve" demonstrate, that may not be the most helpful text for a searcher to decide if the page is relevant:
<img width="686" alt="Screen Shot 2022-03-28 at 5 46 59 PM" src="https://user-images.githubusercontent.com/1335522/160492848-9cf9fdff-435c-4969-b69a-3e7cc005810c.png">

Here's the guidance for a meta description:
> - Your meta description should have the most relevant content of the page. A searcher should know whether they’ve found the right page from the description.
> - The meta description should be between 150-300 characters and it may be truncated down to around 150 characters in some situations.
> - Meta descriptions are used for display but not for ranking.

So to improve on what's automatically extracted, I think the descriptions would need to be generated manually. Having said that, arguably the meta description should also be the first (or nearly) text that the visitor encounters, at the top of the page. For example, on our [Matrices page](https://docs.sympy.org/dev/modules/matrices/matrices.html), the first text the visitor encounters is:

> ## Matrices (linear algebra)
> ### Creating Matrices
> The linear algebra module is designed to be as simple as possible. First, we import and declare our first Matrix object:

It would definitely benefit from a better overview of the topic, which could be the same as the meta description.

So perhaps we should update the documentation style guide to include a 1-2 sentence overview for each page, which would also be used as the meta description. I haven't investigated whether there's some way to automate tagging that overview as the meta description.
