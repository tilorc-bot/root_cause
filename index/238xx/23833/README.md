# 23833: Too many old builds of docs showing up in Google search results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23833](https://github.com/sympy/sympy/issues/23833) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2022-07-25 |
| **Updated** | 2022-07-29 |

## Body

If you Google search "sympy + anything", there will be a ton of results which are random sites hosting copies of very old versions of the documentation. This leads to issues like https://github.com/sympy/sympy/issues/23829 where people don't realize they are viewing something that is out of date. If you Google "[sympy hermite](https://www.google.com/search?q=sympy+hermite)" for example, four of the results on the first page are from other sites, and all of them are from very old versions of SymPy.
<img width="868" alt="Screen Shot 2022-07-25 at 4 06 17 PM" src="https://user-images.githubusercontent.com/71486/180881945-055e2455-b7f9-4d76-abda-8a4070f864dd.png">
<img width="869" alt="Screen Shot 2022-07-25 at 4 06 32 PM" src="https://user-images.githubusercontent.com/71486/180881985-8343f010-3318-4394-9b74-a95274cc1a61.png">

At least here the official docs are the first result. This isn't always the case. When that happens, we need to fix our SEO. Sometimes people search for something that was removed from an older version of the docs, so Google surfaces those docs instead. But even then, people tend to click on results lower on the page in Google results (I think Google ads have trained people to ignore the first result).

In some cases, like the above issue, the docs are being hosted on someone's GitHub pages fork. Other cases are random sites that appear to be nothing but a collection of a bunch of (outdated) open source documentation. Some of them are rather sketchy. The devdoc.net result injects some banner ad on the docs for some cryptocurrency thing. The hubwiz.com result injects very intrusive ads on top of every docs page:
<img width="1466" alt="Screen Shot 2022-07-25 at 4 10 43 PM" src="https://user-images.githubusercontent.com/71486/180882397-e5fe0cc4-6f11-49ef-b914-959986ef2205.png">

I know we can't completely solve this, but I wonder if there's anything we can do to help the situation here. We do have rel="canonical" links in pages, but some of the older versions did not have them. But, for example, the hubwiz site from the above search *does* have `<link href="https://docs.sympy.org/latest/_modules/sympy/functions/special/polynomials.html" rel="canonical" />` in its source. I'm not sure if that does nothing because the link it points to no longer exists, or because Google ignores cross-domain rel="canonical" links (or if Google just ignores rel="canonical" entirely because Google ignores anything that can be abused for SEO).

A good start would be to reach out to people who have the sympy docs hosted on their forks' GitHub pages and ask them to disable GitHub pages on their repos (in most cases, they just used it to push up some demo build a long time ago). 

An idea would be to add some JavaScript to the docs that adds a warning banner to the top of the docs if the domain is not docs.sympy.org. That would probably help for people hosting on forks, but many of the more malicious sites would probably just remove it. (and obviously it would only affect sites in future that host a version of the docs that has the script, but that's the best we can do). 

Is there anything else we can do? 
