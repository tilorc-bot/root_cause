# 16335: Travis stage should be separated more

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16335](https://github.com/sympy/sympy/issues/16335) |
| **State** | open |
| **Labels** | `Travis` |
| **Opened** | 2019-03-19 |
| **Updated** | 2019-03-21 |

## Body

From some discussions #16330

> Well, I suppose that the travis cancels the job in 'stagewise', and if you have some jobs running already, it may not cancel even if a new commit is pushed.
Though I am not sure about my observations, and my information can be wrong.
But if we find that this is true, we may have to separate the third stage.

> To me it seems more like it is user dependent, but I really have no idea. I have just noted that sometimes it cancels when you push something new and sometimes not. I have not really collected information (as it is also hard to know if someone else has cancelled it), but I have recently noticed that for your commits it does not seem to happen.
Will collect a bit more information... (I cancelled them now, btw.)

> I also have the travis on my fork,
https://travis-ci.org/sylee957/sympy
And, actually, It's clearly visible that the travis not canceling the job, if the already running the 3rd stage, right now.

> But, yes you may be correct that it is related to the stage thing, that it only cancels before starting a new stage. I usually commit (some fixes for stupid errors) quite rapidly after my first commit..

There is a suspect that the travis not automatically canceling the build when new commit is pushed, if it is already running a job on a stage.
If it is a case, we may have to partition the third stage.

Do anyone have information about whether it is valid?
