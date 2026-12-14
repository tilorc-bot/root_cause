# 30864: Limit first time contributors to one open PR at a time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30864](https://github.com/sympy/sympy/issues/30864) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2026-10-27 |
| **Updated** | 2026-11-10 |

## Body

This is an easy to implement change that would help slightly with the PR problem. In the past 45 days, there were 50 PRs in total that would have been blocked from opening. In practice, it may block less than that many since Aspiring contributors would still be able open new PRs as long as they closed previous ones. 

We also have the option of applying the one open PR at a time rule to anyone who has merged less than a certain number of PRs. If the limit was applied to both first and second time contributors, 64 PRs would have been blocked. 

<details>
  <summary>How to enable</summary>

1. Navigate to the moderation tab in settings
2. Select "Limit pull requests from users without write access"
3. If we want to only apply this limitation to first time contributors, then select "exempt users based on merged pull requests" and leave it at a minimum of 1 merged PR.

<img width="296" height="239" alt="Image" src="https://github.com/user-attachments/assets/82413912-12f9-4eeb-8fb1-d29f87d45e97" />

Here's what it looks like:

<img width="868" height="613" alt="Image" src="https://github.com/user-attachments/assets/689134e0-e8a5-4b3b-b7d8-0de11a96ec96" />

[Here's a link](https://docs.github.com/en/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository#limiting-concurrent-open-pull-requests-for-users-without-write-access) to the github docs page about this feature.
</details>

Here's how many PRs this rule would have affected in the past 45 days:
| Max open PRs | No merged SymPy PRs | Fewer than 2 merged | Fewer than 3 merged | Fewer than 4 merged |
|---|---|---|---|---|
| 1 | 50 PRs (22 people) | 67 PRs (26 people) | 71 PRs (28 people) | 79 PRs (30 people) |
| 2 | 27 PRs (10 people) | 39 PRs (13 people) | 42 PRs (14 people) | 47 PRs (16 people) |
| 3 | 17 PRs (8 people) | 26 PRs (10 people) | 28 PRs (11 people) | 31 PRs (13 people) |
| 5 | 7 PRs (1 person) | 13 PRs (2 people) | 13 PRs (2 people) | 13 PRs (2 people) |



---

A different but related policy I think might also be worth considering is having sympy-bot auto close PRs from people who have opened an unusual quantity of PRs in other repos. For example, we could close PRs from people who opened PRs as a first time contributor in 2+ distinct 1k star repos within the last 3 days. Here is how many PRs and people it matches in the last 45 days, compared with two periods from before LLMs:



| | Sep–Oct 2026 (last 45 days) | Sep–Dec 2021 (122 days, no GSoC) | Jan–Jun 2022 (181 days, GSoC season) |
|---|---|---|---|
| SymPy PRs from authors without write access | 212 | 272 | 272 |
| New contributors | 78 | 40 | 57 |
| People caught | **22** (28%) | **1** (2.5%) | **2** (4%) |
| PRs closed | **54** | **1** | **3** |
| Established contributors caught | 0 | 0 | 0 |

---
here's a link to a tool claude made to play around with different settings: https://claude.ai/artifact/2ugWowFC6HeTFKiAbJ9FD8

---

this is what it looks like when you try to open a PR over the limit (from github's first time contributor limit feature):

<img width="1491" height="53" alt="Image" src="https://github.com/user-attachments/assets/14cf7881-a21a-44a9-b151-524a8d1b3182" />
