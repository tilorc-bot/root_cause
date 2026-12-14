# 31163: Using AI to write the release notes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31163](https://github.com/sympy/sympy/issues/31163) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-17 |
| **Updated** | 2026-11-23 |

## Body

At the dev meeting today we discussed the possibility of using AI to write the release notes instead of making contributors do it. The main reasoning is that most contributors aren't very good at writing notes anyways.

I had Claude do a test run of using Sonnet agents to write the notes. It grabbed 100 recently merged PRs, stripped the existing release notes, and had Sonnet write notes. A full report is here https://github.com/asmeurer/sympy-ai-release-notes-experiment/blob/main/REPORT.md. 

You can see the comparison of the notes here https://github.com/asmeurer/sympy-ai-release-notes-experiment/blob/main/report/comparisons.md.

Claude also used an Opus judge to try to see which notes it preferred, although I don't know how much weight I would give that (the judge did prefer the Sonnet notes more often than the human ones). I also asked it to try to take into account whether the original notes were likely or not to have been written by AI (I don't know how accurately it guessed this). Everything is in that repo and we can easily run more tests there if we want. 

My initial reaction is that, at least in terms of cost, this is perfectly feasible. The test run on 100 PRs didn't even use up my 5-hour limits on my Claude Max plan. 

At a first pass the AI written notes appear to be usable, although Fable (the model that ran this whole experiment) did note that there were potentially some issues with how Sonnet handled whether a note should be NO ENTRY or not, so we might need to look into that. 
