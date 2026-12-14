# 22399: Current tests can fail depending on terminal width

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22399](https://github.com/sympy/sympy/issues/22399) |
| **State** | open |
| **Labels** | `Testing`, `interactive` |
| **Opened** | 2021-10-31 |
| **Updated** | 2021-11-10 |

## Body

To my surprise, today as I was testing a branch, it failed in the pretty printer tests. Since I had not touched those files, I reverted to the master branch and still had this issue.

It turns out that when I have my terminal on full screen, a test is failed because it is expected to contain a newline, but it does not have it. Indeed, that output fits on one line:
![afbeelding](https://user-images.githubusercontent.com/35560762/139600945-65f29208-5723-4315-962b-86cbdeadbf50.png)

While I appreciate that my screen might be a bit larger than average, I would argue that it is not a completely unreasonable resolution to work at. The issue might be related to working with Ubuntu on WSL2.

Making my terminal smaller indeed solves the failed test.

