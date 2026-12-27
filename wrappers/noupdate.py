# -*- coding: utf-8 -*-
"""Запуск sherlock/holehe/h8mail без их проверок обновлений (лишние внешние запросы).

holehe при старте ходит на PyPI и может сам сделать `pip install --upgrade`."""
import json
import sys
import types

tool = sys.argv[1]
sys.argv = [tool] + sys.argv[2:]

if tool == "holehe":
    from holehe import core
    core.check_update = lambda: None
    core.main()
elif tool == "h8mail":
    from h8mail.utils import run
    run.check_latest_version = lambda: None
    from h8mail.__main__ import main
    main()
elif tool == "sherlock":
    # экономия памяти (512 МБ на Render): pandas нужен только для --xlsx, который бот не использует
    sys.modules["pandas"] = types.ModuleType("pandas")
    from sherlock_project import sherlock as s

    MAX_PAGE = 200 * 1024

    def trim(r, *args, **kwargs):
        # читаем только начало страницы: все ответы остаются в памяти до конца поиска
        r._content = r.raw.read(MAX_PAGE, decode_content=True) or b""
        r._content_consumed = True
        r.raw.close()
        r.encoding = r.encoding or "utf-8"

    original_init = s.SherlockFuturesSession.__init__
    original_request = s.SherlockFuturesSession.request

    def init(self, *args, **kwargs):
        kwargs["max_workers"] = 10
        original_init(self, *args, **kwargs)

    def request(self, method, url, hooks=None, *args, **kwargs):
        hooks = dict(hooks or {})
        current = hooks.get("response", [])
        hooks["response"] = (current if isinstance(current, list) else [current]) + [trim]
        return original_request(self, method, url, hooks, *args, **kwargs)

    s.SherlockFuturesSession.__init__ = init
    s.SherlockFuturesSession.request = request
    latest = json.dumps({"tag_name": "v" + s.__version__})
    # подменяется только get (проверка версии); session() и прочее остаются настоящими
    s.requests = types.SimpleNamespace(**{**vars(s.requests),
                                          "get": lambda *a, **k: types.SimpleNamespace(text=latest)})
    s.main()
else:
    sys.exit("unknown tool")
