# 17597: Have a bot that builds the docstrings on pull requests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17597](https://github.com/sympy/sympy/issues/17597) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2019-09-09 |
| **Updated** | 2020-05-03 |

## Body

For example @sylee957 has done this manually in some PRs, like https://github.com/sympy/sympy/pull/17581. 

It would be great if a bot could detect if a docstring was added or changed in a pull request and build the docs then post a screenshot of it. 

I'm not sure technically how to do it. It might not be easy. 

I signed SymPy up for the GitHub actions beta. We haven't gotten in yet, but I think this would be a good thing to put on there, since it should make it easier to do the comment posting, but also be easier to do the building than in the Heroku bot. 

In the meantime, does anyone have any thoughts on how we might do this? I'm not really sure how to 

1. Detect which docstrings are changed/added
2. Extract a screenshot from the rendered docs for a specific docstring

CC @sympy/gsod 
