# 21270: dsolve_system fails when minpoly tries evaluating "Integral(-1, (t, 0))"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21270](https://github.com/sympy/sympy/issues/21270) |
| **State** | open |
| **Labels** | `polys`, `solvers.solve` |
| **Opened** | 2021-04-09 |
| **Updated** | 2021-04-11 |

## Body

I came across this when solving for a system of ODEs using **dsolve_system**. Only happens when initial conditions are given.

<pre><font color="#008700">In [</font><font color="#33DA7A"><b>1</b></font><font color="#008700">]: </font><font color="#008700"><b>from</b></font> <font color="#0087D7"><b>sympy</b></font> <font color="#008700"><b>import</b></font> *

<font color="#008700">In [</font><font color="#33DA7A"><b>2</b></font><font color="#008700">]: </font>y1 = Function(<font color="#AF5F00">&apos;y1&apos;</font>)

<font color="#008700">In [</font><font color="#33DA7A"><b>3</b></font><font color="#008700">]: </font>t = symbols(<font color="#AF5F00">&apos;t&apos;</font>)

<font color="#008700">In [</font><font color="#33DA7A"><b>4</b></font><font color="#008700">]: </font>dsolve(y1(t).diff(t) + <font color="#008700">1</font>, ics = {y1(<font color="#008700">0</font>):<font color="#008700">0</font>})
<font color="#870000">Out[</font><font color="#F66151"><b>4</b></font><font color="#870000">]: </font>Eq(y1(t), -t)

<font color="#008700">In [</font><font color="#33DA7A"><b>5</b></font><font color="#008700">]: </font>dsolve([y1(t).diff(t) + <font color="#008700">1</font>], ics = {y1(<font color="#008700">0</font>):<font color="#008700">0</font>})
<font color="#C01C28">---------------------------------------------------------------------------</font>
<font color="#C01C28">NotAlgebraic</font>                              Traceback (most recent call last)
<font color="#26A269">&lt;ipython-input-5-4981bc97f8f7&gt;</font> in <font color="#2AA1B3">&lt;module&gt;</font>
<font color="#26A269">----&gt; 1</font><font color="#C01C28"> </font>dsolve<font color="#12488B">([</font>y1<font color="#12488B">(</font>t<font color="#12488B">).</font>diff<font color="#12488B">(</font>t<font color="#12488B">)</font> <font color="#12488B">+</font> <font color="#2AA1B3">1</font><font color="#12488B">],</font> ics <font color="#12488B">=</font> <font color="#12488B">{</font>y1<font color="#12488B">(</font><font color="#2AA1B3">0</font><font color="#12488B">):</font><font color="#2AA1B3">0</font><font color="#12488B">})</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py</font> in <font color="#2AA1B3">dsolve</font><font color="#12488B">(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)</font>
<font color="#26A269"><b>    581</b></font>         <font color="#C01C28"># been solved.</font>
<font color="#26A269"><b>    582</b></font>         <font color="#26A269">try</font><font color="#12488B">:</font>
<font color="#26A269">--&gt; 583</font><font color="#C01C28">             </font>sol <font color="#12488B">=</font> dsolve_system<font color="#12488B">(</font>eq<font color="#12488B">,</font> funcs<font color="#12488B">=</font>func<font color="#12488B">,</font> ics<font color="#12488B">=</font>ics<font color="#12488B">,</font> doit<font color="#12488B">=</font><font color="#26A269">True</font><font color="#12488B">)</font>
<font color="#26A269"><b>    584</b></font>             <font color="#26A269">return</font> sol<font color="#12488B">[</font><font color="#2AA1B3">0</font><font color="#12488B">]</font> <font color="#26A269">if</font> len<font color="#12488B">(</font>sol<font color="#12488B">)</font> <font color="#12488B">==</font> <font color="#2AA1B3">1</font> <font color="#26A269">else</font> sol
<font color="#26A269"><b>    585</b></font>         <font color="#26A269">except</font> NotImplementedError<font color="#12488B">:</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/solvers/ode/systems.py</font> in <font color="#2AA1B3">dsolve_system</font><font color="#12488B">(eqs, funcs, t, ics, doit, simplify)</font>
<font color="#26A269"><b>   2131</b></font>             <font color="#26A269">if</font> ics<font color="#12488B">:</font>
<font color="#26A269"><b>   2132</b></font>                 constants <font color="#12488B">=</font> Tuple<font color="#12488B">(*</font>sol<font color="#12488B">).</font>free_symbols <font color="#12488B">-</font> variables
<font color="#26A269">-&gt; 2133</font><font color="#C01C28">                 </font>solved_constants <font color="#12488B">=</font> solve_ics<font color="#12488B">(</font>sol<font color="#12488B">,</font> funcs<font color="#12488B">,</font> constants<font color="#12488B">,</font> ics<font color="#12488B">)</font>
<font color="#26A269"><b>   2134</b></font>                 sol <font color="#12488B">=</font> <font color="#12488B">[</font>s<font color="#12488B">.</font>subs<font color="#12488B">(</font>solved_constants<font color="#12488B">)</font> <font color="#26A269">for</font> s <font color="#26A269">in</font> sol<font color="#12488B">]</font>
<font color="#26A269"><b>   2135</b></font> 

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py</font> in <font color="#2AA1B3">solve_ics</font><font color="#12488B">(sols, funcs, constants, ics)</font>
<font color="#26A269"><b>    815</b></font>     <font color="#C01C28"># TODO: Use solveset here</font>
<font color="#26A269"><b>    816</b></font>     <font color="#26A269">try</font><font color="#12488B">:</font>
<font color="#26A269">--&gt; 817</font><font color="#C01C28">         </font>solved_constants <font color="#12488B">=</font> solve<font color="#12488B">(</font>subs_sols<font color="#12488B">,</font> constants<font color="#12488B">,</font> dict<font color="#12488B">=</font><font color="#26A269">True</font><font color="#12488B">)</font>
<font color="#26A269"><b>    818</b></font>     <font color="#26A269">except</font> NotImplementedError<font color="#12488B">:</font>
<font color="#26A269"><b>    819</b></font>         solved_constants <font color="#12488B">=</font> <font color="#12488B">[]</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/solvers/solvers.py</font> in <font color="#2AA1B3">solve</font><font color="#12488B">(f, *symbols, **flags)</font>
<font color="#26A269"><b>   1097</b></font>         solution <font color="#12488B">=</font> _solve<font color="#12488B">(</font>f<font color="#12488B">[</font><font color="#2AA1B3">0</font><font color="#12488B">],</font> <font color="#12488B">*</font>symbols<font color="#12488B">,</font> <font color="#12488B">**</font>flags<font color="#12488B">)</font>
<font color="#26A269"><b>   1098</b></font>     <font color="#26A269">else</font><font color="#12488B">:</font>
<font color="#26A269">-&gt; 1099</font><font color="#C01C28">         </font>solution <font color="#12488B">=</font> _solve_system<font color="#12488B">(</font>f<font color="#12488B">,</font> symbols<font color="#12488B">,</font> <font color="#12488B">**</font>flags<font color="#12488B">)</font>
<font color="#26A269"><b>   1100</b></font> 
<font color="#26A269"><b>   1101</b></font>     <font color="#C01C28">#</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/solvers/solvers.py</font> in <font color="#2AA1B3">_solve_system</font><font color="#12488B">(exprs, symbols, **flags)</font>
<font color="#26A269"><b>   1803</b></font>             <font color="#26A269">continue</font>
<font color="#26A269"><b>   1804</b></font> 
<font color="#26A269">-&gt; 1805</font><font color="#C01C28">         </font>poly <font color="#12488B">=</font> g<font color="#12488B">.</font>as_poly<font color="#12488B">(*</font>symbols<font color="#12488B">,</font> extension<font color="#12488B">=</font><font color="#26A269">True</font><font color="#12488B">)</font>
<font color="#26A269"><b>   1806</b></font> 
<font color="#26A269"><b>   1807</b></font>         <font color="#26A269">if</font> poly <font color="#26A269">is</font> <font color="#26A269">not</font> <font color="#26A269">None</font><font color="#12488B">:</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/core/expr.py</font> in <font color="#2AA1B3">as_poly</font><font color="#12488B">(self, *gens, **args)</font>
<font color="#26A269"><b>   1107</b></font> 
<font color="#26A269"><b>   1108</b></font>         <font color="#26A269">try</font><font color="#12488B">:</font>
<font color="#26A269">-&gt; 1109</font><font color="#C01C28">             </font>poly <font color="#12488B">=</font> Poly<font color="#12488B">(</font>self<font color="#12488B">,</font> <font color="#12488B">*</font>gens<font color="#12488B">,</font> <font color="#12488B">**</font>args<font color="#12488B">)</font>
<font color="#26A269"><b>   1110</b></font> 
<font color="#26A269"><b>   1111</b></font>             <font color="#26A269">if</font> <font color="#26A269">not</font> poly<font color="#12488B">.</font>is_Poly<font color="#12488B">:</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/polytools.py</font> in <font color="#2AA1B3">__new__</font><font color="#12488B">(cls, rep, *gens, **args)</font>
<font color="#26A269"><b>    160</b></font>                 <font color="#26A269">return</font> cls<font color="#12488B">.</font>_from_poly<font color="#12488B">(</font>rep<font color="#12488B">,</font> opt<font color="#12488B">)</font>
<font color="#26A269"><b>    161</b></font>             <font color="#26A269">else</font><font color="#12488B">:</font>
<font color="#26A269">--&gt; 162</font><font color="#C01C28">                 </font><font color="#26A269">return</font> cls<font color="#12488B">.</font>_from_expr<font color="#12488B">(</font>rep<font color="#12488B">,</font> opt<font color="#12488B">)</font>
<font color="#26A269"><b>    163</b></font> 
<font color="#26A269"><b>    164</b></font>     <font color="#C01C28"># Poly does not pass its args to Basic.__new__ to be stored in _args so we</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/polytools.py</font> in <font color="#2AA1B3">_from_expr</font><font color="#12488B">(cls, rep, opt)</font>
<font color="#26A269"><b>    290</b></font>         <font color="#12488B">&quot;&quot;&quot;Construct a polynomial from an expression. &quot;&quot;&quot;</font>
<font color="#26A269"><b>    291</b></font>         rep<font color="#12488B">,</font> opt <font color="#12488B">=</font> _dict_from_expr<font color="#12488B">(</font>rep<font color="#12488B">,</font> opt<font color="#12488B">)</font>
<font color="#26A269">--&gt; 292</font><font color="#C01C28">         </font><font color="#26A269">return</font> cls<font color="#12488B">.</font>_from_dict<font color="#12488B">(</font>rep<font color="#12488B">,</font> opt<font color="#12488B">)</font>
<font color="#26A269"><b>    293</b></font> 
<font color="#26A269"><b>    294</b></font>     <font color="#12488B">@</font>classmethod

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/polytools.py</font> in <font color="#2AA1B3">_from_dict</font><font color="#12488B">(cls, rep, opt)</font>
<font color="#26A269"><b>    234</b></font> 
<font color="#26A269"><b>    235</b></font>         <font color="#26A269">if</font> domain <font color="#26A269">is</font> <font color="#26A269">None</font><font color="#12488B">:</font>
<font color="#26A269">--&gt; 236</font><font color="#C01C28">             </font>domain<font color="#12488B">,</font> rep <font color="#12488B">=</font> construct_domain<font color="#12488B">(</font>rep<font color="#12488B">,</font> opt<font color="#12488B">=</font>opt<font color="#12488B">)</font>
<font color="#26A269"><b>    237</b></font>         <font color="#26A269">else</font><font color="#12488B">:</font>
<font color="#26A269"><b>    238</b></font>             <font color="#26A269">for</font> monom<font color="#12488B">,</font> coeff <font color="#26A269">in</font> rep<font color="#12488B">.</font>items<font color="#12488B">():</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/constructor.py</font> in <font color="#2AA1B3">construct_domain</font><font color="#12488B">(obj, **args)</font>
<font color="#26A269"><b>    273</b></font> 
<font color="#26A269"><b>    274</b></font>     coeffs <font color="#12488B">=</font> list<font color="#12488B">(</font>map<font color="#12488B">(</font>sympify<font color="#12488B">,</font> coeffs<font color="#12488B">))</font>
<font color="#26A269">--&gt; 275</font><font color="#C01C28">     </font>result <font color="#12488B">=</font> _construct_simple<font color="#12488B">(</font>coeffs<font color="#12488B">,</font> opt<font color="#12488B">)</font>
<font color="#26A269"><b>    276</b></font> 
<font color="#26A269"><b>    277</b></font>     <font color="#26A269">if</font> result <font color="#26A269">is</font> <font color="#26A269">not</font> <font color="#26A269">None</font><font color="#12488B">:</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/constructor.py</font> in <font color="#2AA1B3">_construct_simple</font><font color="#12488B">(coeffs, opt)</font>
<font color="#26A269"><b>     62</b></font> 
<font color="#26A269"><b>     63</b></font>     <font color="#26A269">if</font> algebraics<font color="#12488B">:</font>
<font color="#26A269">---&gt; 64</font><font color="#C01C28">         </font>domain<font color="#12488B">,</font> result <font color="#12488B">=</font> _construct_algebraic<font color="#12488B">(</font>coeffs<font color="#12488B">,</font> opt<font color="#12488B">)</font>
<font color="#26A269"><b>     65</b></font>     <font color="#26A269">else</font><font color="#12488B">:</font>
<font color="#26A269"><b>     66</b></font>         <font color="#26A269">if</font> floats <font color="#26A269">and</font> complexes<font color="#12488B">:</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/constructor.py</font> in <font color="#2AA1B3">_construct_algebraic</font><font color="#12488B">(coeffs, opt)</font>
<font color="#26A269"><b>    105</b></font>     exts <font color="#12488B">=</font> list<font color="#12488B">(</font>exts<font color="#12488B">)</font>
<font color="#26A269"><b>    106</b></font> 
<font color="#26A269">--&gt; 107</font><font color="#C01C28">     </font>g<font color="#12488B">,</font> span<font color="#12488B">,</font> H <font color="#12488B">=</font> primitive_element<font color="#12488B">(</font>exts<font color="#12488B">,</font> ex<font color="#12488B">=</font><font color="#26A269">True</font><font color="#12488B">,</font> polys<font color="#12488B">=</font><font color="#26A269">True</font><font color="#12488B">)</font>
<font color="#26A269"><b>    108</b></font>     root <font color="#12488B">=</font> sum<font color="#12488B">([</font> s<font color="#12488B">*</font>ext <font color="#26A269">for</font> s<font color="#12488B">,</font> ext <font color="#26A269">in</font> zip<font color="#12488B">(</font>span<font color="#12488B">,</font> exts<font color="#12488B">)</font> <font color="#12488B">])</font>
<font color="#26A269"><b>    109</b></font> 

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/numberfields.py</font> in <font color="#2AA1B3">primitive_element</font><font color="#12488B">(extension, x, ex, coeffs, polys)</font>
<font color="#26A269"><b>    874</b></font>                 <font color="#26A269">raise</font> ValueError<font color="#12488B">(&quot;expected minimal polynomial, got %s&quot;</font> <font color="#12488B">%</font> ext<font color="#12488B">)</font>
<font color="#26A269"><b>    875</b></font>         <font color="#26A269">else</font><font color="#12488B">:</font>
<font color="#26A269">--&gt; 876</font><font color="#C01C28">             </font>f <font color="#12488B">=</font> minpoly<font color="#12488B">(</font>ext<font color="#12488B">,</font> y<font color="#12488B">)</font>
<font color="#26A269"><b>    877</b></font> 
<font color="#26A269"><b>    878</b></font>         F<font color="#12488B">.</font>append<font color="#12488B">(</font>f<font color="#12488B">)</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/numberfields.py</font> in <font color="#2AA1B3">minimal_polynomial</font><font color="#12488B">(ex, x, compose, polys, domain)</font>
<font color="#26A269"><b>    669</b></font> 
<font color="#26A269"><b>    670</b></font>     <font color="#26A269">if</font> compose<font color="#12488B">:</font>
<font color="#26A269">--&gt; 671</font><font color="#C01C28">         </font>result <font color="#12488B">=</font> _minpoly_compose<font color="#12488B">(</font>ex<font color="#12488B">,</font> x<font color="#12488B">,</font> domain<font color="#12488B">)</font>
<font color="#26A269"><b>    672</b></font>         result <font color="#12488B">=</font> result<font color="#12488B">.</font>primitive<font color="#12488B">()[</font><font color="#2AA1B3">1</font><font color="#12488B">]</font>
<font color="#26A269"><b>    673</b></font>         c <font color="#12488B">=</font> result<font color="#12488B">.</font>coeff<font color="#12488B">(</font>x<font color="#12488B">**</font>degree<font color="#12488B">(</font>result<font color="#12488B">,</font> x<font color="#12488B">))</font>

<font color="#26A269">~/.local/lib/python3.8/site-packages/sympy/polys/numberfields.py</font> in <font color="#2AA1B3">_minpoly_compose</font><font color="#12488B">(ex, x, dom)</font>
<font color="#26A269"><b>    583</b></font>         res <font color="#12488B">=</font> _minpoly_rootof<font color="#12488B">(</font>ex<font color="#12488B">,</font> x<font color="#12488B">)</font>
<font color="#26A269"><b>    584</b></font>     <font color="#26A269">else</font><font color="#12488B">:</font>
<font color="#26A269">--&gt; 585</font><font color="#C01C28">         </font><font color="#26A269">raise</font> NotAlgebraic<font color="#12488B">(&quot;%s doesn&apos;t seem to be an algebraic element&quot;</font> <font color="#12488B">%</font> ex<font color="#12488B">)</font>
<font color="#26A269"><b>    586</b></font>     <font color="#26A269">return</font> res
<font color="#26A269"><b>    587</b></font> 

<font color="#C01C28">NotAlgebraic</font>: Integral(-1, (t, 0)) doesn&apos;t seem to be an algebraic element
</pre>


