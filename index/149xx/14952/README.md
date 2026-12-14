# 14952: Speedup Travis tests dramatically

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14952](https://github.com/sympy/sympy/issues/14952) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2018-07-20 |
| **Updated** | 2019-02-09 |

## Body

Here are some ideas that I strongly suggest to consider:

On the main Travis tests, executed for every PR:

* Only test the lowest and highest Python versions we support (currently Python 2.7 and 3.6), and don't test any versions in between

* Find all tests that take more than N seconds to run and mark them as slow. (I suggest N = 1 or perhaps 2, or something like that, not 10 or 60.) Slow tests will have dedicated Travis runs, separate from the rest, and they will only be tested using the newest Python. Fast tests (i.e. tests that run faster than N seconds) will then be run and we can target ~ 30min on a given Travis run, to allow sufficient variation, so that things do not time out. Since all tests run fast, just splitting the tests as we do know should do the job.

* it should be encouraged to write tests that execute very quickly. We should try to rewrite some of our slow tests.

* external dependencies require special handling, again, the goal should be to run quickly.

Then setup a new testing infrastructure, perhaps using Travis, that only tests master, and tests all Python versions that we support. Since we know that our code runs with the lowest and highest Python version, we know that any possible failures should be relatively minor and easy to fix. This "master testing" can also run some of the slow tests, if they are too slow to run on each PR, or any of the other stuff that slows our current Travis down.

We should also use Docker images with preinstalled 3rd party libraries and anything else we need, so that the tests can be executed immediately after the Docker image is loaded.
