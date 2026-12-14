# 15700: Use DejaVu Sans Mono as a webfont in the docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15700](https://github.com/sympy/sympy/issues/15700) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-12-27 |
| **Updated** | 2024-01-27 |

## Body

The CSS in the docs should be set to prefer DejaVu Sans Mono for monospace. That way font substitution issues as described [here](https://github.com/diofant/diofant/issues/744) won't occur if that font is installed. To quote myself:

> It's a font substitution issue. The monospace font that is used for most of the characters doesn't have the ⎟character, so it is replaced from another font. The problem is that it is likely a font that isn't itself monospace, so it doesn't have the right width. Actually I'm not even sure if two different monospace fonts will have the same width as each other. I don't know if it can be fixed with CSS. The best fix I know is to install a font that has all those characters, like DejaVu Sans Mono and set your monospace font in your browser to that. Actually a simple partial fix would be to set the CSS in the docs to prefer that font if it is installed.

Here is what it looks like:

<img width="461" alt="screen shot 2018-12-27 at 2 02 08 pm" src="https://user-images.githubusercontent.com/71486/50494361-030cb700-09e0-11e9-96b9-51aad08936df.png">

Compare this to the same thing with DejaVu Sans Mono (I have it set as my monospace font in my browser settings):

<img width="514" alt="screen shot 2018-12-27 at 2 02 55 pm" src="https://user-images.githubusercontent.com/71486/50494375-1e77c200-09e0-11e9-8362-2439beecf2ba.png">

