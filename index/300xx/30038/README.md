# 30038: Timed out tests in CI do not give a traceback

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30038](https://github.com/sympy/sympy/issues/30038) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2026-07-08 |
| **Updated** | 2026-07-30 |

## Body

For example, from https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037

```
INTERNALERROR> def worker_internal_error(
[220](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:221)
INTERNALERROR>         self, node: WorkerController, formatted_error: str
[221](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:222)
INTERNALERROR>     ) -> None:
[222](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:223)
INTERNALERROR>         """
[223](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:224)
INTERNALERROR>         pytest_internalerror() was called on the worker.
[224](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:225)
INTERNALERROR>     
[225](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:226)
INTERNALERROR>         pytest_internalerror() arguments are an excinfo and an excrepr, which can't
[226](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:227)
INTERNALERROR>         be serialized, so we go with a poor man's solution of raising an exception
[227](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:228)
INTERNALERROR>         here ourselves using the formatted message.
[228](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:229)
INTERNALERROR>         """
[229](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:230)
INTERNALERROR>         self._active_nodes.remove(node)
[230](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:231)
INTERNALERROR>         try:
[231](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:232)
INTERNALERROR> >           assert False, formatted_error
[232](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:233)
INTERNALERROR> E           AssertionError: Traceback (most recent call last):
[233](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:234)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/main.py", line 330, in wrap_session
[234](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:235)
INTERNALERROR> E                 session.exitstatus = doit(config, session) or 0
[235](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:236)
INTERNALERROR> E                                      ~~~~^^^^^^^^^^^^^^^^^
[236](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:237)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/main.py", line 384, in _main
[237](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:238)
INTERNALERROR> E                 config.hook.pytest_runtestloop(session=session)
[238](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:239)
INTERNALERROR> E                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
[239](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:240)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_hooks.py", line 512, in __call__
[240](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:241)
INTERNALERROR> E                 return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
[241](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:242)
INTERNALERROR> E                        ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[242](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:243)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_manager.py", line 120, in _hookexec
[243](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:244)
INTERNALERROR> E                 return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
[244](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:245)
INTERNALERROR> E                        ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[245](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:246)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 167, in _multicall
[246](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:247)
INTERNALERROR> E                 raise exception
[247](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:248)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[248](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:249)
INTERNALERROR> E                 teardown.throw(exception)
[249](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:250)
INTERNALERROR> E                 ~~~~~~~~~~~~~~^^^^^^^^^^^
[250](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:251)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/logging.py", line 816, in pytest_runtestloop
[251](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:252)
INTERNALERROR> E                 return (yield)  # Run all the tests.
[252](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:253)
INTERNALERROR> E                         ^^^^^
[253](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:254)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[254](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:255)
INTERNALERROR> E                 teardown.throw(exception)
[255](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:256)
INTERNALERROR> E                 ~~~~~~~~~~~~~~^^^^^^^^^^^
[256](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:257)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/terminal.py", line 708, in pytest_runtestloop
[257](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:258)
INTERNALERROR> E                 result = yield
[258](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:259)
INTERNALERROR> E                          ^^^^^
[259](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:260)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 121, in _multicall
[260](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:261)
INTERNALERROR> E                 res = hook_impl.function(*args)
[261](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:262)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/xdist/remote.py", line 206, in pytest_runtestloop
[262](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:263)
INTERNALERROR> E                 self.run_one_test()
[263](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:264)
INTERNALERROR> E                 ~~~~~~~~~~~~~~~~~^^
[264](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:265)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/xdist/remote.py", line 227, in run_one_test
[265](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:266)
INTERNALERROR> E                 self.config.hook.pytest_runtest_protocol(item=item, nextitem=nextitem)
[266](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:267)
INTERNALERROR> E                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[267](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:268)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_hooks.py", line 512, in __call__
[268](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:269)
INTERNALERROR> E                 return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
[269](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:270)
INTERNALERROR> E                        ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[270](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:271)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_manager.py", line 120, in _hookexec
[271](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:272)
INTERNALERROR> E                 return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
[272](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:273)
INTERNALERROR> E                        ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[273](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:274)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 167, in _multicall
[274](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:275)
INTERNALERROR> E                 raise exception
[275](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:276)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[276](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:277)
INTERNALERROR> E                 teardown.throw(exception)
[277](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:278)
INTERNALERROR> E                 ~~~~~~~~~~~~~~^^^^^^^^^^^
[278](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:279)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/warnings.py", line 90, in pytest_runtest_protocol
[279](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:280)
INTERNALERROR> E                 return (yield)
[280](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:281)
INTERNALERROR> E                         ^^^^^
[281](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:282)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[282](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:283)
INTERNALERROR> E                 teardown.throw(exception)
[283](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:284)
INTERNALERROR> E                 ~~~~~~~~~~~~~~^^^^^^^^^^^
[284](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:285)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/assertion/__init__.py", line 205, in pytest_runtest_protocol
[285](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:286)
INTERNALERROR> E                 return (yield)
[286](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:287)
INTERNALERROR> E                         ^^^^^
[287](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:288)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[288](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:289)
INTERNALERROR> E                 teardown.throw(exception)
[289](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:290)
INTERNALERROR> E                 ~~~~~~~~~~~~~~^^^^^^^^^^^
[290](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:291)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 53, in run_old_style_hookwrapper
[291](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:292)
INTERNALERROR> E                 return result.get_result()
[292](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:293)
INTERNALERROR> E                        ~~~~~~~~~~~~~~~~~^^
[293](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:294)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_result.py", line 103, in get_result
[294](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:295)
INTERNALERROR> E                 raise exc.with_traceback(tb)
[295](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:296)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 38, in run_old_style_hookwrapper
[296](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:297)
INTERNALERROR> E                 res = yield
[297](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:298)
INTERNALERROR> E                       ^^^^^
[298](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:299)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[299](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:300)
INTERNALERROR> E                 teardown.throw(exception)
[400](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:401)
INTERNALERROR> E                          ~~~~~~~~^^^^^^
[401](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:402)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/ast.py", line 396, in walk
[402](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:403)
INTERNALERROR> E                 todo.extend(iter_child_nodes(node))
[403](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:404)
INTERNALERROR> E                 ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
[404](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:405)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pytest_timeout.py", line 317, in handler
[405](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:406)
INTERNALERROR> E                 timeout_sigalrm(item, settings)
[406](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:407)
INTERNALERROR> E                 ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
[407](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:408)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pytest_timeout.py", line 502, in timeout_sigalrm
[408](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:409)
INTERNALERROR> E                 pytest.fail(PYTEST_FAILURE_MESSAGE % settings.timeout)
[409](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:410)
INTERNALERROR> E                 ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[410](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:411)
INTERNALERROR> E               File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/outcomes.py", line 162, in __call__
[411](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:412)
INTERNALERROR> E                 raise Failed(msg=reason, pytrace=pytrace)
[412](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:413)
INTERNALERROR> E             Failed: Timeout (>10.0s) from pytest-timeout.
[413](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:414)
INTERNALERROR> E           assert False
[414](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:415)
INTERNALERROR> 
[415](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:416)
INTERNALERROR> /opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/xdist/dsession.py:232: AssertionError
[416](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:417)
INTERNALERROR> Traceback (most recent call last):
[417](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:418)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/main.py", line 330, in wrap_session
[418](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:419)
INTERNALERROR>     session.exitstatus = doit(config, session) or 0
[419](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:420)
INTERNALERROR>                          ~~~~^^^^^^^^^^^^^^^^^
[420](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:421)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/main.py", line 384, in _main
[421](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:422)
INTERNALERROR>     config.hook.pytest_runtestloop(session=session)
[422](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:423)
INTERNALERROR>     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
[423](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:424)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_hooks.py", line 512, in __call__
[424](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:425)
INTERNALERROR>     return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
[425](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:426)
INTERNALERROR>            ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[426](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:427)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_manager.py", line 120, in _hookexec
[427](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:428)
INTERNALERROR>     return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
[428](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:429)
INTERNALERROR>            ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[429](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:430)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 167, in _multicall
[430](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:431)
INTERNALERROR>     raise exception
[431](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:432)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[432](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:433)
INTERNALERROR>     teardown.throw(exception)
[433](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:434)
INTERNALERROR>     ~~~~~~~~~~~~~~^^^^^^^^^^^
[434](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:435)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/logging.py", line 816, in pytest_runtestloop
[435](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:436)
INTERNALERROR>     return (yield)  # Run all the tests.
[436](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:437)
INTERNALERROR>             ^^^^^
[437](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:438)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 139, in _multicall
[438](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:439)
INTERNALERROR>     teardown.throw(exception)
[439](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:440)
INTERNALERROR>     ~~~~~~~~~~~~~~^^^^^^^^^^^
[440](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:441)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/_pytest/terminal.py", line 708, in pytest_runtestloop
[441](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:442)
INTERNALERROR>     result = yield
[442](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:443)
INTERNALERROR>              ^^^^^
[443](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:444)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/pluggy/_callers.py", line 121, in _multicall
[444](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:445)
INTERNALERROR>     res = hook_impl.function(*args)
[445](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:446)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/xdist/dsession.py", line 138, in pytest_runtestloop
[446](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:447)
INTERNALERROR>     self.loop_once()
[447](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:448)
INTERNALERROR>     ~~~~~~~~~~~~~~^^
[448](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:449)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/xdist/dsession.py", line 163, in loop_once
[449](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:450)
INTERNALERROR>     call(**kwargs)
[450](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:451)
INTERNALERROR>     ~~~~^^^^^^^^^^
[451](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:452)
INTERNALERROR>   File "/opt/hostedtoolcache/Python/3.14.6/x64/lib/python3.14/site-packages/xdist/dsession.py", line 217, in worker_workerfinished
[452](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:453)
INTERNALERROR>     assert not crashitem, (crashitem, node)
[453](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:454)
INTERNALERROR> AssertionError: ('sympy/utilities/tests/test_wester.py::test_W19', <WorkerController gw3>)
[454](https://github.com/sympy/sympy/actions/runs/28956378267/job/85916637845?pr=30037#step:6:455)
INTERNALERROR> assert not 'sympy/utilities/tests/test_wester.py::test_W19'
```

The test timed out, but there is no traceback from sympy itself, so there's no way to easily tell where the function was when it timed out. This is particularly annoying when the issue is sporadic, which I think is the case here. 
