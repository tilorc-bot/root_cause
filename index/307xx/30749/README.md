# 30749: The new contributors guide probably encourages spam

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30749](https://github.com/sympy/sympy/issues/30749) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-13 |
| **Updated** | 2026-12-04 |

## Body

The guide for new contributors currently contains a lot of advice I think used to be good but is now bad and is likely contributing to the PR spam problem. Furthermore, it's annoying to read because it mixes technical details that are no longer as important with soft advice about how to contribute. 

The guide may seem less important now that new contributors are likely asking AI for help instead of reading it. However, their agents are still likely reading it. Also, I suspect many people contributing to the spam problem genuinely want to help SymPy but are causing spam because they are thoughtlessly following some of the bad advice in the guide. 

I tried [asking](https://claude.ai/share/af89f580-ed85-4604-896e-b1c8c3dc0535) Claude for help "contributing to sympy for the first time" and its response, sourced from the guide, was less than helpful. Here's an excerpt from it:

> **2. Pick an issue.** Look through the issues labeled **“Easy to Fix”**. When you find one you like, comment on it to say you’d like to work on it. If you’re unsure how to approach it, ask in the issue or on the mailing list. You don’t need an issue to open a PR, though; an early draft PR is often the easiest way to start a discussion.

I don't know if starting with a bug fix is still really the best way to start contributing to SymPy.  It's probably better advice to suggest people try to review or study existing PRs first. At the very least I think commenting in an issue that you intend to work on it is unhelpful advice as in my experience most people who do this don't actually end up working on the issue. We also shouldn't be suggesting that people immediately go to the mailing list and ask for help without first doing substantial work trying to understand things themselves. The mailing list probably isn't the right place for new contributors to be asking for help anyways. 

Absent from Claude's response was the type of advice I think would be most useful to someone asking this question: up to date soft advice. This isn't surprising to me because our guide does not really contain much of it. 

I think [scikit-learn's guide](https://scikit-learn.org/dev/developers/contributing.html) has a lot that's worth emulating. For one, the first page or two is soft advice with no code. I like how the [Ways to contribute](https://scikit-learn.org/dev/developers/contributing.html) section emphasizes a lot of ways to contribute over code contributions, which is the last and shortest item in the list. I also like the first sentence of the new contributor's section a lot:
> We recommend new contributors start by reading this contributing guide, in particular [Ways to contribute](https://scikit-learn.org/dev/developers/contributing.html#ways-to-contribute), [Automated Contributions Policy](https://scikit-learn.org/dev/developers/contributing.html#automated-contributions-policy).

I think we should do a big rewrite our guide for new contributors. My one concrete suggestion is to separate the soft advice from the technical details and move it to the start of the guide. Other than that, I think we need to add a lot more soft advice, though I'm not entirely sure what it should be. Should we discourage new contributors from first trying to fix and a bug or issue? Should we advise them to start with reviewing other people's PRs first before starting their own? Maybe we should say that contributing to SymPy is hard to discourage people who think it's an easy project to contribute to which I don't think it is or should be the case.
