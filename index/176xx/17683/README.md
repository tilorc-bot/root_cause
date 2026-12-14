# 17683: Policy on open PRs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17683](https://github.com/sympy/sympy/issues/17683) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2019-10-01 |
| **Updated** | 2020-03-28 |

## Body

I notice that @czgdp1807 and @certik are reviewing open PRs with (I think) the aim of reducing the number of open PRs. I think this is a good thing because there are too many open PRs right now. However it seems to run against current practice so I think it would be good to discuss what the expected policy/workflow for open PRs is supposed to be.

We currently have around 600 open PRs with the oldest being #957 which is 7 years old. New PRs are opened all the time sometimes by new contributors and sometimes by experienced contributors. There are currently around 8000 closed PRs of which around 6000 have been merged. This suggests that roughly 3/4 PRs gets merged and around 10% of all PRs opened (since Github) were never merged or closed. Over the past year the new PRs were opened at an average of 3-4 per day so at that rate we could extrapolate that every 2-3 days a PR is opened that might never get merged or closed.

It seems to be currently accepted practice perhaps inspired by SymPy's "consensus" model that PRs are not generally closed except by the author. It often seems clear to me that a particular PR is unlikely to lead to anything useful but there is no agreed policy for simply closing it so I will leave it to accumulate with the others. This is inconsistent though with the idea that the list of open PRs represents a kind of TODO list that needs to be processed somehow - is that the model we want though?

If the plan is to reduce the number of open PRs then what should the criteria be for an author to keep a PR open? More importantly what should the criteria be for closing another author's PR?

Currently many contributors will leave a PR open even though it is unmergeable and they have no intention of making it mergeable. It seems like the expectation is that it should remain as an open PR until it has been superseded by a merged PR. My own #15449 is an example of this. I mean to find time for it but until then I imagine that simply leaving it there might serve as an inspiration for someone else to continue the work. Maybe I should just close the PR but make sure that the linked issue describes the work done and links to the closed PR.
