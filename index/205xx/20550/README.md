# 20550: [WIP] CAS are not Computer Aided System (Solver)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20550](https://github.com/sympy/sympy/issues/20550) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2020-12-06 |
| **Updated** | 2020-12-13 |

## Body

Hi all, sorry for this provocative title, but I think it is important. 

To make a long story short, CAS in general and here sympy, are impressive when it works, but tends to be a nightmare if not, and bridging the gap might not be so difficult. Of course A=Algebra.

As a user story I've been willing to use CAS (mathematica, maple, maxima, sympy) since 30 years, with indeed some great successes, but also with some failures. I think there are many fundamental reasons for this, but I don't want to discuss it here (or later). 

AFAICJ, the conjunction with python is great, and I decided to try starting coping with this situation. As maybe this issue has been tackled for long, I don't want to lose everyone times. If not, I wrote a simple notebook illustrating the situation with a proposal as a prototype (see `class SystemManual`). The example uses electric equations for which the solution could not be found automatically (or I could not). Then I show that with the help of this new class, and few manipulations (basically as we would do by hands), the solution can be reached. 

**The philosophy is**: ok automatic solving may fail, what are the minimum robust interactions we have to do to help solving it ?
Of course it is a starting point, there are many issues around, and my prototype is just a fast one. Maybe you will find a direct solution to my example (I am not aware of all the solving subtleties, that's an issue), but it will only push forward the automation. What about going the other away around, ie starting from a manual solution, and be robustly computer aided? There are so many interesting things to do.

Looking forward to hearing from you.

[tutorial on manual system.zip](https://github.com/sympy/sympy/files/5648590/tutorial.on.manual.system.zip)

