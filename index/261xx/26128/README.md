# 26128: LaTeX parsing based on LLM (Large language model)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26128](https://github.com/sympy/sympy/issues/26128) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-27 |
| **Updated** | 2025-11-04 |

## Body

A discussion on developing an LLM-based LaTeX parser was initiated here: https://github.com/sympy/sympy/pull/26098. That discussion is being moved here.

[List of local LLMs](https://python.langchain.com/docs/guides/local_llms)

---

## List of existing parsers

- **TeX Live / pdflatex**
  - [TeX Live](https://www.tug.org/texlive/)
  - Language: WEB (Pascal and C)
  - Output formats: PDF, DVI

- **MiKTeX**
  - [MiKTeX](https://miktex.org/)
  - Language: C++
  - Output formats: PDF, DVI

- **XeTeX / xelatex**
  - [XeTeX](http://xetex.sourceforge.net/)
  - Language: WEB (Pascal and C), C++
  - Output formats: PDF, DVI, (XDV with intermediate format)

- **LuaTeX / lualatex**
  - [LuaTeX](http://www.luatex.org/)
  - Language: WEB (Pascal and C), Lua
  - Output formats: PDF, DVI

- **MathJax**
  - [MathJax](https://www.mathjax.org/)
  - Language: JavaScript
  - Output formats: HTML with CSS, MathML, SVG

- **KaTeX**
  - [KaTeX](https://katex.org/)
  - Language: JavaScript
  - Output formats: HTML with CSS

- **LaTeX.js**
  - [LaTeX.js](https://latex.js.org/)
  - Language: JavaScript
  - Output formats: HTML

- **Pandoc**
  - [Pandoc](https://pandoc.org/)
  - Language: Haskell
  - Output formats: HTML, PDF, DOCX, EPUB, and many others (with appropriate output converters)

- **Tectonic**
  - [Tectonic](https://tectonic-typesetting.github.io/en-US/)
  - Language: Rust
  - Output formats: PDF

- **LyX**
  - [LyX](https://www.lyx.org/)
  - Language: C++
  - Output formats: PDF, HTML, RTF, and others via export

- **MathType**
  - [MathType](https://www.wiris.com/en/mathtype/)
  - Language: Unknown (proprietary software)
  - Output formats: HTML, MathML, LaTeX

- **Overleaf**
  - [Overleaf](https://www.overleaf.com/)
  - Language: Primarily JavaScript (online platform)
  - Output formats: PDF (online LaTeX editor)

- **LaTeXML**
  - [LaTeXML](https://github.com/brucemiller/LaTeXML)
  - Language: Perl
  - Output formats: XML, HTML, ePub, MathML

- **pylatexenc**
  - [pylatexenc](https://github.com/phfaist/pylatexenc)
  - Language: Python
  - Output formats: unicode

- **latex2sympy (various incarnations)**
  - [augustt198](https://github.com/augustt198/latex2sympy), [grasple](https://github.com/grasple/latex2sympy), [purdue-tlt](https://github.com/purdue-tlt/latex2sympy), (OrangeX4)[https://github.com/OrangeX4/latex2sympy], (PiCalc)[https://github.com/PiCalc/latex2sympy], (jackatbancast)[https://github.com/jackatbancast/latex2sympy], etc.
  - Language: Python
  - Output formats: SymPy

- **SymPy (latex2sympy-derived ANTLR-based backend)**
  - [Sympy](https://docs.sympy.org/latest/modules/parsing.html#mathrm-latex-parsing-functions-reference)
  - Language: Python, ANTLR
  - Output formats: SymPy, LaTeX, MathML, pretty print (ASCII/Unicode)

- **SymPy (Lark-based backend)**
  - [Sympy](https://docs.sympy.org/latest/modules/parsing.html#mathrm-latex-parsing-functions-reference)
  - Language: Python, Lark
  - Output formats: SymPy, LaTeX, MathML, pretty print (ASCII/Unicode)

- **Matplotlib's mathtext**
  - [matplotlib](https://matplotlib.org/)
  - Language: Python
  - Output formats: Raster images (PNG), Vector images (SVG), and others via matplotlib's backends

- **Emacs Calc**
  - [Emacs Calc](https://www.gnu.org/software/emacs/manual/html_mono/calc.html)
  - Language: Emacs Lisp
  - Output formats: Can output to [SageMath](https://www.sagemath.org/)  via a combination of `math-read-expr` and `math-compose-expr`. See [symtex.el](https://github.com/ultronozm/symtex.el/blob/calc/symtex.el) for an example.
