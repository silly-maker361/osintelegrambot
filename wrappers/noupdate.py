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
    from sherlock_project import sherlock as s
    latest = json.dumps({"tag_name": "v" + s.__version__})
    # подменяется только get (проверка версии); session() и прочее остаются настоящими
    s.requests = types.SimpleNamespace(**{**vars(s.requests),
                                          "get": lambda *a, **k: types.SimpleNamespace(text=latest)})
    s.main()
else:
    sys.exit("unknown tool")
