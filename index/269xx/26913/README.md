# 26913: [DOC] [PDF] (bold) Hat accent in  math renders badly in PDF math

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26913](https://github.com/sympy/sympy/issues/26913) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-04 |
| **Updated** | 2024-08-05 |

## Body

Currently we see

![Capture d’écran 2024-08-04 à 10 39 37](https://github.com/user-attachments/assets/2e371e2b-4c75-4de5-8f05-7eac881eeda3)

on page 1810 of sympy-docs-pdf-1.13.1.pdf.

This issue is somewhat fixed as a collateral by https://github.com/sympy/sympy/pull/26883 which passes option `no-math` to fontspec.

![Capture d’écran 2024-08-04 à 10 32 57](https://github.com/user-attachments/assets/cbb4ef22-14f6-4bca-9ac6-3b802cbba9ee)

But the bold from the legacy TeX fonts is not as nice as the ones from DejaVu Serif one sees in current sympy-docs-pdf-1.13.1.pdf.

Current testing with adding unicode-math (for usage of TeX Gyre DejaVu Math, and removal of no-math option of fontspec which becomes anyhow a no-op) shows potential worse problems.

![Capture d’écran 2024-08-04 à 10 35 31](https://github.com/user-attachments/assets/b054ba89-835f-4e4f-a776-9fa02531154e)

With lualatex + unicode-math it is even worse than that:

![Capture d’écran 2024-08-04 à 10 36 08](https://github.com/user-attachments/assets/90c892d2-e5b2-4d15-a0d0-d8524919064b)



The rationale for opening this issue is to keep an eye on math hats :smiley:.  Putting this on record as a reminder to keep math hats under surveyance.
