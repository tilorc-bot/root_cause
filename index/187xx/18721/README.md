# 18721: process_series is slightly odd?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18721](https://github.com/sympy/sympy/issues/18721) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-02-24 |
| **Updated** | 2020-02-25 |

## Body

Hi,
I was messing around with the backend and process_series in plot.py, and I wonder if there's not a bug lurking in there. Let me begin by saying that I found this out by playing around with [this thing here](https://stackoverflow.com/a/46813804/959894). I am aware that sympy now has quite good subplot facilities, so I don't need this particular approach anymore, but nevertheless, the weird behavior of process_series has me scratching my head, see [this](https://github.com/sympy/sympy/blob/413dfe7ba58d0ddac413e350a6961eb831ce759f/sympy/plotting/plot.py#L1235)

Specifically, there is special treatment where series_list either gets wrapped in brackets or doesn't, and I'm not sure if these heuristics are always correct. They might always work right now as used in sympy, but maybe that's because the code paths aren't being exercised by whatever unit tests are being used?

In my case, I found that I could bypass the problem by not calling process_series() and instead doing what it does by hand. The correct behavior for me was to do: backend._process_series(backend.parent._series, ax, backend.parent)

Roughly speaking, I bypass the wrapping in brackets [], and then it works for me.

Anyway, hope this helps, and apologies if this is a false alert.

